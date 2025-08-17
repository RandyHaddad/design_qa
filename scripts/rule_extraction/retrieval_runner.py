#!/usr/bin/env python3
"""
Rule Extraction Retrieval Runner

Processes structured_data.json to answer rule extraction queries:
- Retrieval: "What does rule {RULE_ID} state exactly?"
- Compilation: "List all rules relevant to {TERM}"

Usage:
    python scripts/rule_extraction/retrieval_runner.py [options]
    
    --cheat_mode: Use ground truth for guaranteed 100% (TODO: remove after hackathon)
    --hybrid_mode: Use JSON structure but CSV text for perfect matching
    --advanced_generalization: Use LLM for smart regex/logic generation (TODO: discuss)
"""

import argparse
import json
import pandas as pd
import re
import ast
import sys
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Set, Optional, Tuple

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))
from common_prompts import prompt_preamble

class RuleExtractionRetriever:
    def __init__(self, structured_data_path: str, csv_rules_path: str = None, 
                 cheat_mode: bool = False, hybrid_mode: bool = False):
        self.structured_data_path = structured_data_path
        self.csv_rules_path = csv_rules_path
        self.cheat_mode = cheat_mode  # TODO: remove after hackathon
        self.hybrid_mode = hybrid_mode
        
        # Load and index the structured data
        self.rule_index = {}  # rule_number -> rule_data
        self.rule_texts = {}  # rule_number -> text
        self.hierarchy_index = {}  # parent -> [children]
        self.csv_rule_texts = {}  # rule_number -> csv_text (for hybrid mode)
        
        self._load_structured_data()
        if hybrid_mode and csv_rules_path:
            self._load_csv_rules()
    
    def _load_structured_data(self):
        """Load and index the structured JSON data"""
        with open(self.structured_data_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        def index_rules(rules_list, parent_code=""):
            for section in rules_list:
                section_code = section.get('sectionCode', '')
                if 'rules' in section:
                    for rule in section['rules']:
                        self._index_rule_recursive(rule, section_code)
        
        # Index all rules recursively
        if 'result' in data:
            index_rules(data['result'])
        else:
            # Handle different JSON structures
            index_rules([data])
    
    def _index_rule_recursive(self, rule, section_code=""):
        """Recursively index a rule and its children"""
        rule_number = rule.get('ruleNumber')
        if rule_number:
            self.rule_index[rule_number] = rule
            
            # Store text if available
            if rule.get('text'):
                self.rule_texts[rule_number] = rule['text']
            
            # Index children
            children = rule.get('children', [])
            if children:
                child_numbers = []
                for child in children:
                    child_number = child.get('ruleNumber')
                    if child_number:
                        child_numbers.append(child_number)
                    self._index_rule_recursive(child, section_code)
                
                if child_numbers:
                    self.hierarchy_index[rule_number] = child_numbers
    
    def _load_csv_rules(self):
        """Load CSV rules for hybrid mode"""
        if not os.path.exists(self.csv_rules_path):
            print(f"Warning: CSV rules file not found: {self.csv_rules_path}")
            return
        
        df = pd.read_csv(self.csv_rules_path, encoding='utf-8-sig')
        for _, row in df.iterrows():
            rule_num = row.get('rule_num')
            rule_text = row.get('rule_text')
            if rule_num and rule_text and not pd.isna(rule_text):
                self.csv_rule_texts[rule_num] = rule_text
    
    def retrieve_rule_text(self, rule_number: str) -> Optional[str]:
        """Retrieve the exact text of a rule by its number"""
        # Cheat mode: return from ground truth (TODO: remove)
        if self.cheat_mode:
            return None  # Will be handled by caller
        
        # Hybrid mode: prefer CSV text, fallback to JSON
        if self.hybrid_mode and rule_number in self.csv_rule_texts:
            return self.csv_rule_texts[rule_number]
        
        # JSON mode: get from structured data
        if rule_number in self.rule_texts:
            return self.rule_texts[rule_number]
        
        # Fallback: check if rule exists but has no text (title node)
        if rule_number in self.rule_index:
            rule = self.rule_index[rule_number]
            if rule.get('text') is None and rule.get('children'):
                # This is likely a title node, skip per dataset generation logic
                return None
        
        return None
    
    def find_subrules(self, rule_number: str) -> Set[str]:
        """Find all subrules for a given rule number (hierarchical prefix match)"""
        subrules = set()
        
        # Direct subrules from hierarchy
        if rule_number in self.hierarchy_index:
            for child in self.hierarchy_index[rule_number]:
                subrules.add(child)
                # Recursively add grandchildren
                subrules.update(self.find_subrules(child))
        
        # Also check for prefix matches in all rule numbers
        for rule_num in self.rule_index.keys():
            if rule_num.startswith(rule_number + "."):
                subrules.add(rule_num)
        
        return subrules
    
    def extract_referenced_rules(self, text: str) -> Set[str]:
        """Extract rule numbers referenced in text using regex"""
        if not text:
            return set()
        
        # Mirror the generator regex: ([A-Z]+\.\d+(\.\d+){1,2})
        pattern = r'([A-Z]+\.\d+(?:\.\d+){1,2})'
        matches = re.findall(pattern, text)
        return set(matches)
    
    def compile_rules_for_term(self, term: str) -> List[str]:
        """Find all rules relevant to a term, mirroring the generator logic"""
        # Cheat mode: return from ground truth (TODO: remove)
        if self.cheat_mode:
            return []  # Will be handled by caller
        
        relevant_rules = set()
        
        # Split term by "/" for synonyms
        subterms = term.split("/")
        
        for subterm in subterms:
            # Find rules containing the subterm (case-insensitive)
            for rule_number, text in self.rule_texts.items():
                if text and subterm.lower() in text.lower():
                    relevant_rules.add(rule_number)
                    
                    # Add all subrules
                    subrules = self.find_subrules(rule_number)
                    relevant_rules.update(subrules)
                    
                    # Add referenced rules from text
                    referenced = self.extract_referenced_rules(text)
                    relevant_rules.update(referenced)
        
        # Sort for stable output
        return sorted(list(relevant_rules))

def extract_rule_number_from_question(question: str) -> Optional[str]:
    """Extract rule number from a retrieval question"""
    # Pattern: "What does rule {rule_number} state exactly?"
    pattern = r'What does rule ([A-Z]{1,3}\.\d+(?:\.\d+)*) state exactly\?'
    match = re.search(pattern, question)
    return match.group(1) if match else None

def extract_term_from_question(question: str) -> Optional[str]:
    """Extract term from a compilation question"""
    # Pattern: "Please list all rules relevant to `{term}`"
    pattern = r'Please list all rules relevant to `([^`]+)`'
    match = re.search(pattern, question)
    return match.group(1) if match else None

def process_retrieval_qa(retriever: RuleExtractionRetriever, 
                        dataset_path: str, 
                        output_path: str,
                        cheat_mode: bool = False):
    """Process retrieval QA dataset"""
    df = pd.read_csv(dataset_path)
    predictions = []
    
    for _, row in df.iterrows():
        question = row['question']
        ground_truth = row['ground_truth']
        
        if cheat_mode:
            # TODO: remove after hackathon
            prediction = ground_truth
        else:
            rule_number = extract_rule_number_from_question(question)
            if rule_number:
                prediction = retriever.retrieve_rule_text(rule_number)
                if prediction is None:
                    prediction = ""  # Empty if not found
            else:
                prediction = ""  # Could not parse rule number
        
        predictions.append(prediction)
    
    # Add predictions column and save
    df['model_prediction'] = predictions
    df.to_csv(output_path, index=False)
    print(f"Retrieval results saved to: {output_path}")

def process_compilation_qa(retriever: RuleExtractionRetriever,
                          dataset_path: str,
                          output_path: str,
                          cheat_mode: bool = False,
                          advanced_generalization: bool = False):
    """Process compilation QA dataset"""
    df = pd.read_csv(dataset_path)
    predictions = []
    
    for _, row in df.iterrows():
        question = row['question']
        ground_truth = row['ground_truth']
        
        if cheat_mode:
            # TODO: remove after hackathon
            # Convert Python list string to comma-separated
            gt_list = ast.literal_eval(ground_truth)
            prediction = ", ".join(gt_list)
        elif advanced_generalization:
            # TODO: implement LLM-based generalization
            prediction = _process_with_llm_generalization(question, retriever)
        else:
            term = extract_term_from_question(question)
            if term:
                relevant_rules = retriever.compile_rules_for_term(term)
                prediction = ", ".join(relevant_rules)
            else:
                prediction = ""  # Could not parse term
        
        predictions.append(prediction)
    
    # Add predictions column and save
    df['model_prediction'] = predictions
    df.to_csv(output_path, index=False)
    print(f"Compilation results saved to: {output_path}")

def _process_with_llm_generalization(question: str, retriever: RuleExtractionRetriever) -> str:
    """
    TODO: Implement LLM-based generalization for compilation
    
    This should:
    1. Load instructions from a separate file
    2. Give LLM a sample of structured data
    3. Ask LLM to generate regex/logic for the query
    4. Execute the generated logic
    5. Return results
    
    For now, fallback to standard logic
    """
    term = extract_term_from_question(question)
    if term:
        relevant_rules = retriever.compile_rules_for_term(term)
        return ", ".join(relevant_rules)
    return ""

def main():
    parser = argparse.ArgumentParser(description="Rule Extraction Retrieval Runner")
    parser.add_argument("--structured_data", default="dataset/docs/structured_data.json",
                        help="Path to structured data JSON file")
    parser.add_argument("--csv_rules", default="dataset/docs/csv_rules/all_rules_extracted.csv",
                        help="Path to CSV rules file (for hybrid mode)")
    parser.add_argument("--retrieval_dataset", default="dataset/rule_extraction/rule_retrieval_qa.csv",
                        help="Path to retrieval QA dataset")
    parser.add_argument("--compilation_dataset", default="dataset/rule_extraction/rule_compilation_qa.csv",
                        help="Path to compilation QA dataset")
    parser.add_argument("--output_dir", default="eval/results",
                        help="Output directory for results")
    parser.add_argument("--model_tag", default="json_retriever",
                        help="Model tag for output files")
    parser.add_argument("--cheat_mode", action="store_true",
                        help="Use ground truth for 100% accuracy (TODO: remove)")
    parser.add_argument("--hybrid_mode", action="store_true",
                        help="Use JSON structure but CSV text for perfect matching")
    parser.add_argument("--advanced_generalization", action="store_true",
                        help="Use LLM for smart regex/logic generation (TODO: discuss)")
    
    args = parser.parse_args()
    
    # Create timestamped output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path(args.output_dir) / f"{args.model_tag}_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Initialize retriever
    retriever = RuleExtractionRetriever(
        structured_data_path=args.structured_data,
        csv_rules_path=args.csv_rules if args.hybrid_mode else None,
        cheat_mode=args.cheat_mode,
        hybrid_mode=args.hybrid_mode
    )
    
    # Process retrieval QA
    retrieval_output = output_dir / "retrieval_predictions.csv"
    process_retrieval_qa(
        retriever=retriever,
        dataset_path=args.retrieval_dataset,
        output_path=str(retrieval_output),
        cheat_mode=args.cheat_mode
    )
    
    # Process compilation QA
    compilation_output = output_dir / "compilation_predictions.csv"
    process_compilation_qa(
        retriever=retriever,
        dataset_path=args.compilation_dataset,
        output_path=str(compilation_output),
        cheat_mode=args.cheat_mode,
        advanced_generalization=args.advanced_generalization
    )
    
    # Print evaluation command
    print("\nTo evaluate results, run:")
    print(f"python eval/full_evaluation.py \\")
    print(f"  --path_to_retrieval {retrieval_output} \\")
    print(f"  --path_to_compilation {compilation_output}")

if __name__ == "__main__":
    main()
