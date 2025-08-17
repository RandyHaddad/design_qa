# GraphRAG Input Format Analysis for FSAE Rules

## Available Input Options

### 1. PDF: `dataset/docs/FSAE_Rules_2024_V1.pdf`
**Format**: Adobe PDF
**Pros**:
- Original source document with all formatting intact
- Contains images, tables, and figures
- Official version with complete layout

**Cons**:
- Requires PDF extraction preprocessing
- May have OCR artifacts or formatting issues
- GraphRAG doesn't natively support PDF
- Complex table and figure extraction needed

**GraphRAG Compatibility**: ❌ Not directly supported

### 2. Text: `dataset/docs/rules_pdfplumber1.txt`
**Format**: Plain text extraction from PDF
**Pros**:
- Directly supported by GraphRAG
- Clean text format
- Preserves rule structure and numbering
- ~5,226 lines of structured content

**Cons**:
- May lose some formatting context
- Table structures might be flattened
- No metadata preservation
- Limited hierarchical structure information

**GraphRAG Compatibility**: ✅ Fully supported

### 3. Structured JSON: `dataset/docs/structured_data.json`
**Format**: Hierarchical JSON with nested rule structure
**Pros**:
- Perfect hierarchical preservation
- Rich metadata (rule numbers, titles, parent-child relationships)
- Clean text content in each node
- Maintains rule taxonomy structure
- Best for entity relationship extraction

**Cons**:
- Currently incomplete (only partial extraction shown)
- Requires custom preprocessing for GraphRAG format
- More complex to configure

**GraphRAG Compatibility**: ✅ Supported with proper configuration

### 4. CSV: `dataset/docs/csv_rules/all_rules_extracted.csv`
**Format**: Tabular data with rule_num and rule_text columns
**Pros**:
- Directly supported by GraphRAG
- Clean rule segmentation
- Easy metadata handling
- 4,238 individual rules extracted
- Perfect for entity extraction per rule

**Cons**:
- Loses hierarchical relationships
- No parent-child rule connections
- Limited contextual information

**GraphRAG Compatibility**: ✅ Fully supported

## Detailed Analysis Based on EDA Findings

### From Comprehensive EDA Report:
- **Total Rules**: 1,192 in retrieval dataset
- **Rule Sections**: 9 major categories (F, EV, T, D, IC, etc.)
- **Average Rule Length**: 193 characters
- **Complex Terms**: Some rules reference 240+ related rules
- **Rule Distribution**: F(230), EV(212), T(194), D(170), IC(121)

### From Compilation Analysis:
- **Cross-references**: Heavy interconnection between rules
- **Hierarchical Structure**: Rules have sub-rules (e.g., T.7.1.1, T.7.1.3)
- **Context Dependencies**: Rules often reference other rules
- **Metadata Importance**: Rule numbers crucial for relationship mapping

## Recommendation: Hybrid Approach

### Primary Input: CSV Format (`all_rules_extracted.csv`)
**Reasoning**:
1. **Clean Segmentation**: Each rule is properly isolated
2. **Direct GraphRAG Support**: No preprocessing required
3. **Entity Extraction Optimized**: One rule per text unit ideal for entity identification
4. **Relationship Discovery**: GraphRAG can discover cross-references in text
5. **Metadata Preservation**: Rule numbers as entity identifiers

### Secondary Input: Structured JSON (Future Enhancement)
**Reasoning**:
1. **Hierarchical Relationships**: Explicit parent-child relationships
2. **Rich Context**: Titles and structural information preserved
3. **Advanced Querying**: Better support for hierarchical queries
4. **Complete Structure**: Once fully extracted, provides perfect taxonomy

## Recommended GraphRAG Configuration

### For CSV Input:
```yaml
input:
  type: "csv"
  file_type: "csv"
  base_dir: "./input"
  file_encoding: "utf-8"
  text_column: "rule_text"
  source_column: "rule_num"

chunks:
  size: 300
  overlap: 50
  strategy: "tokens"
  group_by: "source"  # Group by rule number

entity_extraction:
  entity_types: ["RULE", "REQUIREMENT", "MEASUREMENT", "COMPONENT", "PROCEDURE", "REFERENCE"]
  
relationship_extraction:
  enabled: true
  max_relationships: 20
```

### Entity Types for FSAE Rules:
- **RULE**: Rule numbers and references (e.g., "T.7.1", "F.3.2.1")
- **REQUIREMENT**: Specific requirements and constraints
- **MEASUREMENT**: Dimensions, speeds, forces, etc.
- **COMPONENT**: Vehicle parts and systems
- **PROCEDURE**: Testing and inspection procedures
- **REFERENCE**: Cross-references to other rules

### Chunking Strategy:
- **Rule-Based Chunking**: Each rule as a separate text unit
- **Small Overlap**: 50 tokens to capture cross-references
- **Metadata Preservation**: Rule numbers as source identifiers

## Implementation Phases

### Phase 1: CSV-Based GraphRAG
1. Use `all_rules_extracted.csv` as primary input
2. Configure entity extraction for rule-specific types
3. Enable relationship extraction for cross-references
4. Test with sample queries from compilation dataset

### Phase 2: Enhanced Processing
1. Add text preprocessing to clean rule text
2. Implement rule reference normalization
3. Add custom entity types for domain-specific terms
4. Optimize chunking for rule hierarchies

### Phase 3: JSON Integration (Future)
1. Complete structured JSON extraction
2. Create hybrid input combining CSV rules + JSON hierarchy
3. Implement hierarchical community detection
4. Add parent-child relationship preservation

## Expected GraphRAG Outputs

### Entity Tables:
- **Rules**: All rule numbers with descriptions
- **Components**: Vehicle parts mentioned across rules
- **Requirements**: Specific requirements and constraints
- **Measurements**: Dimensional and performance specifications

### Relationship Tables:
- **Rule References**: Cross-references between rules
- **Component Requirements**: Which rules apply to which components
- **Hierarchical Relationships**: Parent-child rule structures
- **Compliance Dependencies**: Which rules depend on others

### Community Structure:
- **Safety Rules**: F.8, F.9, T.3 (brake systems, safety)
- **Electrical Systems**: EV.*, IC.8 (electrical requirements)
- **Structural Requirements**: F.5, F.6, F.7 (chassis, frame)
- **Aerodynamic Rules**: T.7.* (bodywork, aerodynamics)
- **Technical Specifications**: T.*, V.* (general technical)

## Quality Assurance Recommendations

1. **Validation Queries**: Test with known rule relationships
2. **Entity Verification**: Verify extracted rule numbers match dataset
3. **Relationship Accuracy**: Check cross-reference extraction quality
4. **Community Relevance**: Ensure communities align with rule sections
5. **Coverage Analysis**: Verify all rules are properly processed

This analysis provides a clear path forward for implementing GraphRAG with your FSAE rules, optimizing for the specific characteristics and requirements of your dataset.
