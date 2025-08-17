"""
FSAE Rules PDF Splitter Script

This script splits the FSAE Rules 2024 V1 PDF document into separate PDF files
for each major section based on predefined page ranges.

Author: Design QA Team
Date: 2024
"""

import os
from pathlib import Path
import PyPDF2
from datetime import datetime

def create_output_directory():
    """
    Creates the output directory for split PDF files.
    
    Returns:
        str: Path to the created directory
    """
    # Create timestamp for unique folder naming
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = os.path.join("pdfs", f"fsae_sections_{timestamp}")
    
    # Create directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"📁 Created output directory: {os.path.abspath(output_dir)}")
    return output_dir

def split_pdf_by_pages(input_pdf_path, output_dir, section_name, start_page, end_page):
    """
    Splits a PDF file by extracting specific page ranges and saving as new PDF.
    
    Args:
        input_pdf_path (str): Path to the input PDF file
        output_dir (str): Directory where the split PDF will be saved
        section_name (str): Name of the section (e.g., "GR_General_Regulations")
        start_page (int): Starting page number (1-indexed)
        end_page (int): Ending page number (1-indexed)
    
    Returns:
        str: Path to the created PDF file, or None if failed
    """
    try:
        # Open the input PDF file
        with open(input_pdf_path, 'rb') as input_file:
            # Create PDF reader object
            pdf_reader = PyPDF2.PdfReader(input_file)
            total_pages = len(pdf_reader.pages)
            
            # Validate page ranges
            if start_page < 1 or end_page > total_pages:
                print(f"  ⚠️ Invalid page range for {section_name}: {start_page}-{end_page} (PDF has {total_pages} pages)")
                return None
            
            # Create PDF writer object for the output
            pdf_writer = PyPDF2.PdfWriter()
            
            # Add pages to the writer (convert to 0-indexed)
            for page_num in range(start_page - 1, end_page):
                if page_num < total_pages:
                    page = pdf_reader.pages[page_num]
                    pdf_writer.add_page(page)
            
            # Create output filename
            output_filename = f"{section_name}.pdf"
            output_path = os.path.join(output_dir, output_filename)
            
            # Write the split PDF to file
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
            
            # Calculate number of pages extracted
            pages_extracted = end_page - start_page + 1
            print(f"  ✓ Created {output_filename} ({pages_extracted} pages: {start_page}-{end_page})")
            
            return output_path
            
    except Exception as e:
        print(f"  ⚠️ Error splitting {section_name}: {str(e)}")
        return None

def main():
    """
    Main function that orchestrates the PDF splitting process.
    """
    print("=== FSAE Rules PDF Splitter ===")
    print("Splitting FSAE Rules 2024 V1 into section-specific PDFs...")
    
    # Define the input PDF path
    input_pdf_path = "C:/Users/rafit/DesignQA/design_qa/dataset/docs/FSAE_Rules_2024_V1.pdf"
    
    # Verify input file exists
    if not os.path.exists(input_pdf_path):
        print(f"❌ Error: Input PDF not found at {input_pdf_path}")
        print("Please ensure the FSAE Rules PDF is located at the specified path.")
        return
    
    print(f"📄 Input PDF: {input_pdf_path}")
    
    # Create output directory
    output_dir = create_output_directory()
    
    # Define section information with page ranges
    # Based on the provided page mapping from the user
    sections = [
        {
            "code": "GR",
            "name": "GR_General_Regulations",
            "description": "General Regulations",
            "start_page": 5,
            "end_page": 10
        },
        {
            "code": "AD", 
            "name": "AD_Administrative_Regulations",
            "description": "Administrative Regulations",
            "start_page": 11,
            "end_page": 14
        },
        {
            "code": "DR",
            "name": "DR_Document_Requirements", 
            "description": "Document Requirements",
            "start_page": 16,
            "end_page": 17
        },
        {
            "code": "V",
            "name": "V_Vehicle_Requirements",
            "description": "Vehicle Requirements", 
            "start_page": 19,
            "end_page": 22
        },
        {
            "code": "F",
            "name": "F_Chassis_and_Structural",
            "description": "Chassis and Structural",
            "start_page": 23,
            "end_page": 53
        },
        {
            "code": "T",
            "name": "T_Technical_Aspects",
            "description": "Technical Aspects",
            "start_page": 54,
            "end_page": 73
        },
        {
            "code": "VE",
            "name": "VE_Vehicle_and_Driver_Equipment",
            "description": "Vehicle and Driver Equipment",
            "start_page": 74,
            "end_page": 77
        },
        {
            "code": "IC",
            "name": "IC_Internal_Combustion_Engine_Vehicles",
            "description": "Internal Combustion Engine Vehicles",
            "start_page": 78,
            "end_page": 88
        },
        {
            "code": "EV",
            "name": "EV_Electric_Vehicles",
            "description": "Electric Vehicles",
            "start_page": 89,
            "end_page": 108
        },
        {
            "code": "IN",
            "name": "IN_Technical_Inspection",
            "description": "Technical Inspection",
            "start_page": 109,
            "end_page": 117
        },
        {
            "code": "S",
            "name": "S_Static_Events",
            "description": "Static Events",
            "start_page": 118,
            "end_page": 124
        },
        {
            "code": "D",
            "name": "D_Dynamic_Events",
            "description": "Dynamic Events",
            "start_page": 125,
            "end_page": 140
        }
    ]
    
    print(f"\n=== Processing {len(sections)} Sections ===")
    
    # Track successful splits
    successful_splits = []
    failed_splits = []
    
    # Process each section
    for section in sections:
        print(f"\nProcessing {section['code']} - {section['description']}")
        print(f"  Pages: {section['start_page']} to {section['end_page']}")
        
        # Split the PDF for this section
        result_path = split_pdf_by_pages(
            input_pdf_path=input_pdf_path,
            output_dir=output_dir,
            section_name=section['name'],
            start_page=section['start_page'],
            end_page=section['end_page']
        )
        
        # Track results
        if result_path:
            successful_splits.append({
                'section': section['code'],
                'file': result_path,
                'pages': f"{section['start_page']}-{section['end_page']}"
            })
        else:
            failed_splits.append(section['code'])
    
    # Print summary
    print("\n" + "="*50)
    print("=== SPLIT SUMMARY ===")
    print(f"✅ Successfully split: {len(successful_splits)} sections")
    print(f"❌ Failed splits: {len(failed_splits)} sections")
    
    if successful_splits:
        print(f"\n📁 All files saved to: {os.path.abspath(output_dir)}")
        print("\nSuccessful splits:")
        for split in successful_splits:
            print(f"  - {split['section']}: {os.path.basename(split['file'])} (pages {split['pages']})")
    
    if failed_splits:
        print(f"\nFailed sections: {', '.join(failed_splits)}")
    
    # Create an index file with section information
    create_index_file(output_dir, sections, successful_splits)
    
    print("\n🎉 PDF splitting process completed!")

def create_index_file(output_dir, sections, successful_splits):
    """
    Creates an index file with information about all split sections.
    
    Args:
        output_dir (str): Directory where files are saved
        sections (list): List of all section definitions
        successful_splits (list): List of successfully created files
    """
    index_path = os.path.join(output_dir, "sections_index.txt")
    
    try:
        with open(index_path, 'w') as f:
            f.write("FSAE Rules 2024 V1 - Section Index\n")
            f.write("=" * 40 + "\n\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Total sections: {len(sections)}\n")
            f.write(f"Successfully split: {len(successful_splits)}\n\n")
            
            f.write("Section Details:\n")
            f.write("-" * 20 + "\n")
            
            for section in sections:
                status = "✅" if any(s['section'] == section['code'] for s in successful_splits) else "❌"
                f.write(f"{status} {section['code']}: {section['description']}\n")
                f.write(f"   Pages: {section['start_page']}-{section['end_page']}\n")
                f.write(f"   File: {section['name']}.pdf\n\n")
        
        print(f"📋 Index file created: sections_index.txt")
        
    except Exception as e:
        print(f"⚠️ Warning: Could not create index file: {str(e)}")

# Run the script
if __name__ == "__main__":
    main()
