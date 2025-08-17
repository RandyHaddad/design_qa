from pathlib import Path
from reducto import Reducto
import os
from dotenv import load_dotenv

print("=== FSAE Rules Structured Data Extraction ===")
print("Initializing extraction pipeline...")

# Load environment variables
load_dotenv()
api_key = os.getenv("REDUCTO_API_KEY")
if not api_key:
    print("⚠️ Warning: REDUCTO_API_KEY not found in environment variables")
    print("   Please set this in your .env file")

# Initialize Reducto client with timeout settings
client = Reducto(
    api_key=api_key,
    timeout=300.0  # Set timeout to 5 minutes (300 seconds)
)
print("✓ Reducto client initialized with 5-minute timeout")

# Upload the PDF file
pdf_path = "C:/Users/rafit/DesignQA/design_qa/dataset/docs/FSAE_Rules_2024_V1.pdf"
print(f"Uploading PDF: {pdf_path}")
try:
    upload = client.upload(file=Path(pdf_path))
    print("✓ PDF uploaded successfully")
except Exception as e:
    print(f"⚠️ Error uploading PDF: {str(e)}")
    print("  - Trying with a different timeout configuration...")
    
    # Try with a different client configuration
    import httpx
    client = Reducto(
        api_key=api_key,
        timeout=httpx.Timeout(300.0, connect=60.0)  # More specific timeout settings
    )
    upload = client.upload(file=Path(pdf_path))
    print("✓ PDF uploaded successfully with adjusted timeout")

# Parse the document
options = {
  "extraction_mode": "metadata",
  "chunking": {
    "chunk_mode": "disabled"
  },
  "table_summary": {
    "enabled": True,
    "prompt": ""
  },
  "figure_summary": {
    "enabled": True,
    "prompt": "Start your summary with  \"FIGURE SUMMARY:\" and then clearly describe the visual content of the image so that the blind can understand the content.",
    "override": False
  },
  "filter_blocks": [
    "Header",
    "Footer",
    "Comment",
    "Page Number"
  ]
}
advanced_options = {}
experimental_options = {}


print("\n=== Parsing Document ===")
print("Parsing the FSAE Rules PDF document...")

try:
    parse_result = client.parse.run(
        document_url=upload,
        options=options,
        advanced_options=advanced_options,
        experimental_options=experimental_options
    )
except Exception as e:
    print(f"⚠️ Error parsing document: {str(e)}")

print(f"✓ Document successfully parsed with Job ID: {parse_result.job_id}")
print("================================================")


# Split the document into sections
split_description = [
  {
    "name": "GR – General Regulations",
    "description": "GR – General Regulations\n"
  },
  {
    "name": "AD – Administrative Regulations",
    "description": "AD – Administrative Regulations"
  },
  {
    "name": "DR – Document Requirements",
    "description": "DR – Document Requirements"
  },
  {
    "name": "V – Vehicle Requirements",
    "description": "V – Vehicle Requirements"
  },
  {
    "name": "F – Chassis and Structural",
    "description": "F – Chassis and Structural"
  },
  {
    "name": "T – Technical Aspects",
    "description": "T – Technical Aspects"
  },
  {
    "name": "VE – Vehicle and Driver Equipment",
    "description": "VE – Vehicle and Driver Equipment"
  },
  {
    "name": "IC – Internal Combustion Engine Vehicles",
    "description": "IC – Internal Combustion Engine Vehicles"
  },
  {
    "name": "EV – Electric Vehicles",
    "description": "EV – Electric Vehicles"
  },
  {
    "name": "IN – Technical Inspection",
    "description": "IN – Technical Inspection"
  },
  {
    "name": "S – Static Events",
    "description": "S – Static Events"
  },
  {
    "name": "D – Dynamic Events",
    "description": "D – Dynamic Events"
  }
]
split_rules = "Split the document into the applicable sections.\n\nCustom rules:\nSplit into the following sections\n\nTop-level Sections\n\nExtra\nGR – General Regulations\n\nAD – Administrative Regulations\n\nDR – Document Requirements\n\nV – Vehicle Requirements\n\nF – Chassis and Structural\n\nT – Technical Aspects\n\nVE – Vehicle and Driver Equipment\n\nIC – Internal Combustion Engine Vehicles\n\nEV – Electric Vehicles\n\nIN – Technical Inspection\n\nS – Static Events\n\nD – Dynamic Events"

print("\n=== Splitting Document into Sections ===")
print("Identifying major rule sections in the FSAE Rules document...")

try:
    split_result = client.split.run(
        document_url=f"jobid://{parse_result.job_id}",
        # document_url=f"jobId://e1c6ba59-4f14-4b4f-b6f8-40de706bca14",
        split_description=split_description,
        split_rules=split_rules
    )
except Exception as e:
    print(f"⚠️ Error splitting document: {str(e)}")

print(f"✓ Document successfully split into {len(split_result.result.splits)} sections")
print(f"\n=== SPLIT RESULT JOB ID ===")
print(f"Split result job ID: {split_result.job_id if hasattr(split_result, 'job_id') else 'N/A'}")
print("==============================")

schema={
    "type": "object",
    "properties": {
    "section_code": {
        "type": "string",
        "description": "The section identifier (e.g., 'GR')."
    },
    "title": {
        "type": "string",
        "description": "The section title (e.g., 'GENERAL REGULATIONS')."
    },
    "rules": {
        "type": "array",
        "items": {
        "type": "object",
        "properties": {
            "rule_number": {
            "type": "string",
            "description": "The rule identifier (e.g., 'GR.1')."
            },
            "title": {
            "type": "string",
            "description": "The rule title."
            },
            "text": {
            "type": "string",
            "description": "Verbatim rule text."
            },
            "children": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                "rule_number": {
                    "type": "string",
                    "description": "The subrule identifier (e.g., 'GR.1.1')."
                },
                "title": {
                    "type": "string",
                    "description": "The subrule title."
                },
                "text": {
                    "type": "string",
                    "description": "Verbatim subrule text."
                },
                "children": {
                    "type": "array",
                    "items": {
                    "type": "object",
                    "properties": {
                        "rule_number": {
                        "type": "string",
                        "description": "The further subrule identifier (e.g., 'GR.1.1.1')."
                        },
                        "title": {
                        "type": "string",
                        "description": "The further subrule title."
                        },
                        "text": {
                        "type": "string",
                        "description": "Verbatim further subrule text."
                        },
                        "children": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                            "rule_number": {
                                "type": "string",
                                "description": "The additional subrule identifier (e.g., 'GR.1.1.1.1')."
                            },
                            "title": {
                                "type": "string",
                                "description": "The additional subrule title."
                            },
                            "text": {
                                "type": "string",
                                "description": "Verbatim additional subrule text."
                            }
                            },
                            "required": [
                            "rule_number",
                            "title",
                            "text"
                            ]
                        },
                        "description": "Array of additional subrules."
                        }
                    },
                    "required": [
                        "rule_number",
                        "title",
                        "text",
                        "children"
                    ]
                    },
                    "description": "Array of further subrules."
                },
                "cross_references": {
                    "type": "array",
                    "items": {
                    "type": "object",
                    "properties": {
                        "rule_id": {
                        "type": "string",
                        "description": "Referenced rule identifier."
                        }
                    },
                    "required": [
                        "rule_id"
                    ]
                    },
                    "description": "Array of referenced rule IDs."
                },
                "figures": {
                    "type": "array",
                    "items": {
                    "type": "object",
                    "properties": {
                        "figure_url": {
                        "type": "string",
                        "description": "Link or path to the figure image."
                        },
                        "figure_description": {
                        "type": "string",
                        "description": "Caption or description of the figure."
                        }
                    },
                    "required": [
                        "figure_url",
                        "figure_description"
                    ]
                    },
                    "description": "Array of figures related to the rule."
                },
                "enrichment": {
                    "type": "object",
                    "properties": {
                    "interpretation": {
                        "type": "string",
                        "description": "AI-generated explanation of the rule."
                    },
                    "possible_q&a": {
                        "type": "array",
                        "items": {
                        "type": "object",
                        "properties": {
                            "q": {
                            "type": "string",
                            "description": "Question related to the rule."
                            },
                            "a": {
                            "type": "string",
                            "description": "Answer to the question."
                            }
                        },
                        "required": [
                            "q",
                            "a"
                        ]
                        },
                        "description": "Array of anticipated Q&A pairs."
                    },
                    "examples": {
                        "type": "array",
                        "items": {
                        "type": "object",
                        "properties": {
                            "example": {
                            "type": "string",
                            "description": "Concrete design scenario or application."
                            }
                        },
                        "required": [
                            "example"
                        ]
                        },
                        "description": "Array of design scenarios or applications."
                    },
                    "domain_category": {
                        "type": "string",
                        "description": "Category of the rule."
                    },
                    "metadata": {
                        "type": "object",
                        "properties": {
                        "confidence_score": {
                            "type": "number",
                            "description": "Confidence score between 0 and 1."
                        },
                        "risk_of_enrichment": {
                            "type": "string",
                            "enum": [
                            "Low",
                            "Medium",
                            "High"
                            ],
                            "description": "Risk level of enrichment."
                        },
                        "assumptions_made": {
                            "type": "array",
                            "items": {
                            "type": "object",
                            "properties": {
                                "assumption": {
                                "type": "string",
                                "description": "Explicit assumption made."
                                }
                            },
                            "required": [
                                "assumption"
                            ]
                            },
                            "description": "Assumptions used in enrichment."
                        }
                        },
                        "required": [
                        "confidence_score",
                        "risk_of_enrichment",
                        "assumptions_made"
                        ],
                        "description": "Metadata for enrichment."
                    }
                    },
                    "required": [
                    "interpretation",
                    "possible_q&a",
                    "examples",
                    "domain_category",
                    "metadata"
                    ],
                    "description": "Enrichment details for the rule."
                }
                },
                "required": [
                "rule_number",
                "title",
                "text",
                "children",
                "cross_references",
                "figures",
                "enrichment"
                ]
            },
            "description": "Array of subrules."
            }
        },
        "required": [
            "rule_number",
            "title",
            "text",
            "children"
        ]
        },
        "description": "Array of rule objects."
    }
    },
    "required": [
    "section_code",
    "title",
    "rules"
    ]
}
system_prompt="Be precise, thorough, and accurate.\n\nCustom rules:\n# Custom Rules for FSAE Rule Extraction\n\nYou are an information extraction engine.\nYour task is to parse Formula SAE rules text into a nested JSON structure.\n\n## Hierarchy\n- Rules follow the numbering hierarchy:\n  - Section codes like \"GR\", \"AD\", \"DR\", etc.\n  - Main rules like \"GR.1\"\n  - Sub-rules like \"GR.1.1\", \"GR.1.2\"\n  - Further subclauses like \"GR.1.4.2\"\n- You must preserve the hierarchy exactly as in the source.\n- Parent rules may contain \"children\": [], with subrules nested inside.\n\n## Special Handling\n- If a rule references another rule, include them in a \"cross_references\" field (array of rule IDs).\n- If a rule contains figures, you must include them in a \"figures\" array of objects with:\n  - \"figure_url\": link or relative path to the figure image.\n  - \"figure_description\": the caption or description of the figure from the rules.\n- The \"text\" field must always contain the verbatim rule text (no rephrasing).\n\n## Enrichment\nEach rule must have an \"enrichment\" block containing:\n- interpretation: AI-generated plain-language explanation of the rule.\n- possible_q&a: Array of anticipated Q&A pairs.\n- examples: Array of concrete design scenarios or applications.\n- domain_category: One of [Safety, Performance, Design, Documentation].\n\n### Enrichment Metadata\nWithin \"enrichment\", include a \"metadata\" block with:\n- confidence_score: Float between 0 and 1.\n- risk_of_enrichment: Low / Medium / High.\n- assumptions_made: Array of explicit assumptions used in generating enrichment.\n\n## Output Format\nReturn a JSON array of sections. Each section has:\n- section_code: The section identifier (e.g., \"GR\").\n- title: The section title (e.g., \"GENERAL REGULATIONS\").\n- rules: Array of rule objects.\n\nEach rule object has:\n- rule_number\n- title\n- text\n- children (array of subrules)\n- cross_references (array)\n- figures (array or null)\n- enrichment (object as defined above)\n\n## Example\n[\n  {\n    \"section_code\": \"GR\",\n    \"title\": \"GENERAL REGULATIONS\",\n    \"rules\": [\n      {\n        \"rule_number\": \"GR.1\",\n        \"title\": \"FORMULA SAE COMPETITION OBJECTIVE\",\n        \"text\": null,\n        \"children\": [\n          {\n            \"rule_number\": \"GR.1.1\",\n            \"title\": \"Collegiate Design Series\",\n            \"text\": \"SAE International's Collegiate Design Series (CDS) programs prepare undergraduate and graduate engineering students...\",\n            \"children\": [],\n            \"cross_references\": [],\n            \"figures\": [\n              {\n                \"figure_url\": \"figures/GR-1-1.png\",\n                \"figure_description\": \"Figure 1: Example of team collaboration process for CDS competitions.\"\n              }\n            ],\n            \"enrichment\": {\n              \"interpretation\": \"This rule explains the purpose of the CDS program: to prepare students for real-world engineering challenges.\",\n              \"possible_q&a\": [\n                {\"q\": \"What does CDS stand for?\", \"a\": \"Collegiate Design Series.\"},\n                {\"q\": \"What skills does CDS emphasize?\", \"a\": \"Project management, collaboration, applying industry regulations.\"}\n              ],\n              \"examples\": [\n                \"Students organize budgets and timelines for vehicle design.\",\n                \"Teams collaborate across disciplines like mechanical and electrical engineering.\"\n              ],\n              \"domain_category\": \"Documentation\",\n              \"metadata\": {\n                \"confidence_score\": 0.92,\n                \"risk_of_enrichment\": \"Low\",\n                \"assumptions_made\": [\"Assumes 'real world application' refers to design + build competitions.\"]\n              }\n            }\n          }\n        ]\n      }\n    ]\n  }\n]\n"

# Extract information from each section using the same schema and system prompt
extract_results = {}
section_names = [
    "GR – General Regulations",
    "AD – Administrative Regulations",
    "DR – Document Requirements",
    "V – Vehicle Requirements",
    "F – Chassis and Structural",
    "T – Technical Aspects",
    "VE – Vehicle and Driver Equipment",
    "IC – Internal Combustion Engine Vehicles",
    "EV – Electric Vehicles",
    "IN – Technical Inspection",
    "S – Static Events",
    "D – Dynamic Events"
]

print("\n=== Starting Extraction Process ===")
print(f"Processing {len(section_names)} sections from the FSAE Rules document")

# Create results directory upfront
import os
import json
from datetime import datetime

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
results_dir = os.path.join("results", f"structured_data_{timestamp}")
os.makedirs(results_dir, exist_ok=True)
print(f"Results will be saved to: {os.path.abspath(results_dir)}")

# Extract information from each section using the same schema and system prompt
for section_name in section_names:
    print(f"Processing section: {section_name}")
    
    # Find the corresponding split section
    split_section = next((s for s in split_result.result.splits if s.name == section_name), None)
    
    if split_section:
        print(f"  - Found split section with {len(split_section.pages)} pages")
        
        try:
            # Extract using the predefined schema and system_prompt
            extract_result = client.extract.run(
                document_url=f"jobid://{parse_result.job_id}",
                # document_url=f"jobId://e1c6ba59-4f14-4b4f-b6f8-40de706bca14",
                # Use page numbers from split result for this section
                advanced_options={"page_range": { "start": split_section.pages[0], "end": split_section.pages[-1] }},
                schema=schema,
                system_prompt=system_prompt,
                array_extract={
                    "enabled": False
                },
                generate_citations=False,
                spreadsheet_agent=False,
                include_images=True
            )
            
            # Store the result using section code as key
            section_code = section_name.split(" – ")[0]  # Extract "GR", "AD", etc.
            extract_results[section_code] = extract_result
            print(f"  ✓ Successfully extracted {section_code} section")
            
            # Save the result immediately
            filename = os.path.join(results_dir, f"{section_code}_rules.json")
            with open(filename, "w") as f:
                json.dump(extract_result.result, f, indent=2)
            print(f"  ✓ Saved {section_code} rules to {filename}")
            
        except Exception as e:
            print(f"  ⚠️ Error extracting {section_name}: {str(e)}")
            continue
            
    else:
        print(f"  ⚠️ No split section found for {section_name}")

print(f"\n✓ Completed extraction for {len(extract_results)} sections")


print("\n=== Creating Combined Results File ===")
print(f"Total sections processed: {len(extract_results)}")

# Create a combined file with all results
combined_results = {section_code: result.result for section_code, result in extract_results.items()}
combined_file = os.path.join(results_dir, "all_sections.json")
with open(combined_file, "w") as f:
    json.dump(combined_results, f, indent=2)

print(f"✓ Combined file saved to {combined_file}")
print(f"\n✅ All extraction results saved to:\n   {os.path.abspath(results_dir)}")
print(f"   - Individual section files: {len(extract_results)} files")
print(f"   - Combined results file: all_sections.json")

print(f"\n=== JOB ID SUMMARY FOR FUTURE USE ===")
print(f"Parse Job ID: {parse_result.job_id}")
print(f"Split Job ID: {split_result.job_id if hasattr(split_result, 'job_id') else 'N/A'}")
print(f"\nTo continue extraction with just the job ID:")
print(f"client.extract.run(document_url=f\"jobid://{parse_result.job_id}\", ...)")
print("=======================================")