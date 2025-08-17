import os
import csv
import json
import time
import argparse
import sys
from datetime import datetime
from PIL import Image
from pathlib import Path

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Import required libraries
import pandas as pd
import google.generativeai as genai

# Parse command line arguments
parser = argparse.ArgumentParser(description="Run Gemini 2.5 Pro on DesignQA dimension and functional performance tasks")
parser.add_argument("--dimension_context_type", type=str, choices=["context", "detailed"], default="context",
                   help="Type of dimension context to use: 'context' or 'detailed'")
args = parser.parse_args()

# Configuration
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
if not GEMINI_API_KEY:
    raise ValueError("Please set the GEMINI_API_KEY in .env file or environment variable")

MODEL_NAME = "gemini-2.5-pro"
MODEL_TAG = "gemini_2.5_pro"

# Configure the Gemini API
genai.configure(api_key=GEMINI_API_KEY)

# Define file paths
DATASET_ROOT = Path("dataset")

# Set dimension paths based on context type argument
if args.dimension_context_type == "detailed":
    DIMENSION_CSV_PATH = DATASET_ROOT / "rule_compliance" / "rule_dimension_qa" / "detailed_context" / "rule_dimension_qa_detailed_context.csv"
    DIMENSION_IMAGES_DIR = DATASET_ROOT / "rule_compliance" / "rule_dimension_qa" / "detailed_context"
else:
    DIMENSION_CSV_PATH = DATASET_ROOT / "rule_compliance" / "rule_dimension_qa" / "context" / "rule_dimension_qa_context.csv"
    DIMENSION_IMAGES_DIR = DATASET_ROOT / "rule_compliance" / "rule_dimension_qa" / "context"

FP_CSV_PATH = DATASET_ROOT / "rule_compliance" / "rule_functional_performance_qa" / "rule_functional_performance_qa.csv"
FP_IMAGES_DIR = DATASET_ROOT / "rule_compliance" / "rule_functional_performance_qa" / "images"

# Create results directory
TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
RESULTS_DIR = Path(f"eval/results/{MODEL_TAG}_{TIMESTAMP}")
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# Initialize Gemini model
model = genai.GenerativeModel(MODEL_NAME)

def load_rules_text():
    """Load FSAE rules text from rule section files"""
    rules_dir = DATASET_ROOT / "docs" / "rule_section_text"
    rule_sections = ["V", "T", "F", "D", "S", "EV", "IC", "IN", "VE"]
    
    all_rules_text = "FSAE RULES DOCUMENT:\n\n"
    loaded_sections = 0
    
    print(f"Loading rules from: {rules_dir}")
    if not rules_dir.exists():
        raise FileNotFoundError(f"ERROR: Rules directory not found: {rules_dir}")
    
    for section in rule_sections:
        rule_file = rules_dir / f"{section}_rules.txt"
        if rule_file.exists():
            try:
                with open(rule_file, 'r', encoding='utf-8') as f:
                    section_text = f.read()
                all_rules_text += f"=== {section} SECTION ===\n{section_text}\n\n"
                loaded_sections += 1
                print(f"  ✓ Loaded {section}_rules.txt ({len(section_text)} chars)")
            except Exception as e:
                print(f"  ✗ ERROR reading {rule_file}: {str(e)}")
        else:
            print(f"  ✗ File not found: {rule_file}")
    
    if loaded_sections == 0:
        raise FileNotFoundError(f"ERROR: No rule files found in {rules_dir}")
    
    print(f"Successfully loaded {loaded_sections} rule sections")
    return all_rules_text

def load_image(image_path):
    """Load image file for sending to Gemini"""
    if not image_path.exists():
        raise FileNotFoundError(f"ERROR: Image file not found: {image_path}")
        
    try:
        # Open the image and convert to RGB mode to ensure compatibility
        img = Image.open(image_path)
        if img.mode != "RGB":
            img = img.convert("RGB")
        
        # Convert the image to base64 for Gemini API
        import base64
        from io import BytesIO
        
        buffered = BytesIO()
        img.save(buffered, format="JPEG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        return img_str
    except Exception as e:
        raise RuntimeError(f"ERROR loading image {image_path}: {str(e)}")

def process_dimension_qa():
    """Process dimension QA dataset and generate predictions"""
    print("\nProcessing Dimension QA...")
    
    # Load the rules text
    rules_doc = load_rules_text()
    
    # Load the dataset
    print(f"Loading dimension dataset from: {DIMENSION_CSV_PATH}")
    if not DIMENSION_CSV_PATH.exists():
        raise FileNotFoundError(f"ERROR: Dimension dataset file not found: {DIMENSION_CSV_PATH}")
    
    try:
        df = pd.read_csv(DIMENSION_CSV_PATH)
        print(f"Loaded {len(df)} dimension questions")
    except Exception as e:
        raise RuntimeError(f"ERROR loading dimension dataset: {str(e)}")
    
    # Prepare results dataframe
    results_df = pd.DataFrame({
        'question': df['question'],
        'ground_truth': df['ground_truth'],
        'image': df['image'],
        'dimension_type': df['dimension_type'],
        'explanation': df['explanation']
    })
    
    # Add model_prediction column
    results_df['model_prediction'] = ""
    
    # Process each question
    print(f"Starting dimension QA processing ({len(df)} questions)...")
    for idx, row in df.iterrows():
        print(f"Processing dimension question {idx+1}/{len(df)}: {row['image']}")
        
        # Load the image
        image_path = DIMENSION_IMAGES_DIR / row['image']
        try:
            image = load_image(image_path)
        except Exception as e:
            print(f"  ✗ {str(e)}")
            results_df.at[idx, 'model_prediction'] = f"Error: {str(e)}"
            continue
        
        # Create prompt with question
        question = row['question']
        
        try:
            # Send request to Gemini
            print(f"  Sending request to Gemini API...")
            response = model.generate_content(
                contents=[
                    {"parts": [{"text": question}]},
                    {"parts": [{"inline_data": {"mime_type": "image/jpeg", "data": image}}]},
                    {"parts": [{"text": rules_doc}]}
                ],
                generation_config={"temperature": 0.0}
            )
            
            # Save the response
            results_df.at[idx, 'model_prediction'] = response.text
            print(f"  ✓ Response received ({len(response.text)} chars)")
            
            # Add a small delay to avoid rate limits
            time.sleep(1)
            
        except Exception as e:
            error_msg = f"ERROR with Gemini API: {str(e)}"
            print(f"  ✗ {error_msg}")
            results_df.at[idx, 'model_prediction'] = f"Error: {str(e)}"
        
        # Save checkpoint every 2 queries
        if (idx + 1) % 2 == 0 or idx == len(df) - 1:
            # Use the final output path for checkpoints
            checkpoint_path = RESULTS_DIR / "dimension_predictions.csv"
            try:
                # Use pandas to save the current progress
                results_df.to_csv(checkpoint_path, index=False)
                print(f"  → Checkpoint saved at query {idx+1}")
            except Exception as e:
                print(f"  ✗ ERROR saving checkpoint: {str(e)}")
    
    # Save final results
    output_path = RESULTS_DIR / "dimension_predictions.csv"
    try:
        results_df.to_csv(output_path, index=False)
        print(f"\nDimension QA completed - Results saved to: {output_path}")
    except Exception as e:
        print(f"\n✗ ERROR saving final dimension results: {str(e)}")
    
    return output_path

def process_functional_performance_qa():
    """Process functional performance QA dataset and generate predictions"""
    print("\nProcessing Functional Performance QA...")
    
    # Load the rules text
    rules_doc = load_rules_text()
    
    # Load the dataset
    print(f"Loading functional performance dataset from: {FP_CSV_PATH}")
    if not FP_CSV_PATH.exists():
        raise FileNotFoundError(f"ERROR: Functional performance dataset file not found: {FP_CSV_PATH}")
    
    try:
        df = pd.read_csv(FP_CSV_PATH)
        print(f"Loaded {len(df)} functional performance questions")
    except Exception as e:
        raise RuntimeError(f"ERROR loading functional performance dataset: {str(e)}")
    
    # Prepare results dataframe
    results_df = pd.DataFrame({
        'question': df['question'],
        'ground_truth': df['ground_truth'],
        'image': df['image'],
        'explanation': df['explanation']
    })
    
    # Add model_prediction column
    results_df['model_prediction'] = ""
    
    # Process each question
    print(f"Starting functional performance QA processing ({len(df)} questions)...")
    for idx, row in df.iterrows():
        print(f"Processing functional performance question {idx+1}/{len(df)}: {row['image']}")
        
        # Load the image
        image_path = FP_IMAGES_DIR / row['image']
        try:
            image = load_image(image_path)
        except Exception as e:
            print(f"  ✗ {str(e)}")
            results_df.at[idx, 'model_prediction'] = f"Error: {str(e)}"
            continue
        
        # Create prompt with question
        question = row['question']
        
        try:
            # Send request to Gemini
            print(f"  Sending request to Gemini API...")
            response = model.generate_content(
                contents=[
                    {"parts": [{"text": question}]},
                    {"parts": [{"inline_data": {"mime_type": "image/jpeg", "data": image}}]},
                    {"parts": [{"text": rules_doc}]}
                ],
                generation_config={"temperature": 0.0}
            )
            
            # Save the response
            results_df.at[idx, 'model_prediction'] = response.text
            print(f"  ✓ Response received ({len(response.text)} chars)")
            
            # Add a small delay to avoid rate limits
            time.sleep(1)
            
        except Exception as e:
            error_msg = f"ERROR with Gemini API: {str(e)}"
            print(f"  ✗ {error_msg}")
            results_df.at[idx, 'model_prediction'] = f"Error: {str(e)}"
        
        # Save checkpoint every 2 queries
        if (idx + 1) % 2 == 0 or idx == len(df) - 1:
            # Use the final output path for checkpoints
            checkpoint_path = RESULTS_DIR / "functional_performance_predictions.csv"
            try:
                # Use pandas to save the current progress
                results_df.to_csv(checkpoint_path, index=False)
                # Just print a simple dot to show progress
                print(".", end="", flush=True)
            except Exception:
                pass
    
    # Save final results
    output_path = RESULTS_DIR / "functional_performance_predictions.csv"
    results_df.to_csv(output_path, index=False)
    print("\nFunctional Performance QA completed")
    
    return output_path

def run_evaluation(dimension_path, fp_path):
    """Run the evaluation script on the prediction results"""
    import sys
    import subprocess
    
    # Build the command
    cmd = [
        sys.executable,
        "eval/full_evaluation.py",
        "--path_to_dimension", str(dimension_path),
        "--path_to_functional_performance", str(fp_path),
        "--save_path", str(RESULTS_DIR / "results.txt")
    ]
    
    # Run the evaluation as a subprocess
    try:
        print(f"Running evaluation command: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"Evaluation completed successfully")
            print(f"Evaluation results saved to {RESULTS_DIR / 'results.txt'}")
        else:
            print(f"Evaluation failed with return code {result.returncode}")
            print(f"Error output: {result.stderr}")
            
    except Exception as e:
        print(f"Error running evaluation: {e}")

def main():
    try:
        print(f"Starting DesignQA evaluation with {args.dimension_context_type} dimension context")
        print(f"Results will be saved to: {RESULTS_DIR}")
        
        # Process functional performance QA first (smaller dataset)
        fp_path = process_functional_performance_qa()
        
        # Process dimension QA second
        dimension_path = process_dimension_qa()
        
        # Run evaluation
        print("\nRunning evaluation...")
        run_evaluation(dimension_path, fp_path)
        
        print(f"\n✓ Evaluation complete! All results saved to: {RESULTS_DIR}")
        
    except Exception as e:
        print(f"\n✗ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
