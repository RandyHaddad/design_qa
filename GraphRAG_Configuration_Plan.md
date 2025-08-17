# GraphRAG Configuration Plan for FSAE Rules

## Executive Summary

Based on the comprehensive EDA analysis and compilation rules mapping, this document outlines the optimal GraphRAG configuration for processing FSAE rules. The configuration is designed to handle the unique characteristics of engineering regulations, including hierarchical rule structures, cross-references, and domain-specific terminology.

## Key Insights from EDA Analysis

### Rule Complexity Distribution
- **Simple Terms**: "Transponder" (3 rules), "BOTS" (40 rules)
- **Medium Complexity**: "Aerodynamic" (32 rules), "Brake System" (53 rules)
- **High Complexity**: "Material properties" (240 rules), "Tube/Tubing" (194 rules)

### Rule Section Distribution
- **F (Chassis/Structural)**: 230 rules - Most complex section
- **EV (Electric Vehicles)**: 212 rules - Heavy cross-referencing
- **T (Technical Aspects)**: 194 rules - Broad technical coverage
- **D (Dynamic Events)**: 170 rules - Performance specifications
- **IC (Internal Combustion)**: 121 rules - Engine-specific

### Cross-Reference Patterns
- Rules heavily reference other rules (e.g., "See section T.3.2")
- Hierarchical dependencies (T.7 → T.7.1 → T.7.1.1)
- Component-requirement mappings span multiple sections

## Recommended GraphRAG Configuration

### Primary Configuration File: `settings.yaml`

```yaml
# GraphRAG Configuration for FSAE Rules
llm:
  api_key: ${GRAPHRAG_API_KEY}
  type: openai_chat
  model: gpt-4-turbo-preview
  model_supports_json: true
  max_tokens: 4000
  temperature: 0.1
  request_timeout: 180.0
  api_base: null
  api_version: null
  organization: null
  deployment_name: null
  tokens_per_minute: 150000
  requests_per_minute: 10000
  max_retries: 10
  max_retry_wait: 10.0
  sleep_on_rate_limit_recommendation: true
  concurrent_requests: 25

embeddings:
  api_key: ${GRAPHRAG_API_KEY}
  type: openai_embedding
  model: text-embedding-3-large
  max_tokens: 8191
  request_timeout: 180.0
  api_base: null
  api_version: null
  organization: null
  deployment_name: null
  tokens_per_minute: 150000
  requests_per_minute: 10000
  max_retries: 10
  max_retry_wait: 10.0
  sleep_on_rate_limit_recommendation: true
  concurrent_requests: 25

input:
  type: csv
  file_type: csv
  base_dir: "./input"
  file_encoding: utf-8
  file_pattern: ".*\\.csv$"
  text_column: rule_text
  source_column: rule_num
  timestamp_column: null
  timestamp_format: null
  title_column: null

cache:
  type: file
  base_dir: "./cache"

storage:
  type: file
  base_dir: "./output"

# Optimized for FSAE rule structure
chunks:
  size: 400  # Larger chunks for complete rule context
  overlap: 100  # Higher overlap to capture cross-references
  group_by_columns: ["rule_num"]  # Group by rule number
  strategy: tokens

# Entity extraction optimized for engineering rules
entity_extraction:
  entity_types: ["RULE", "REQUIREMENT", "COMPONENT", "MEASUREMENT", "PROCEDURE", "MATERIAL", "SAFETY_REQUIREMENT", "PERFORMANCE_SPEC"]
  max_gleanings: 3
  strategy:
    type: graph_intelligence
  llm:
    max_tokens: 3000
    temperature: 0.0
  prompt: |
    You are an expert in Formula SAE engineering regulations. Extract entities from the given text that represent:
    - RULE: Rule numbers and references (e.g., T.7.1, F.3.2.1, EV.5.4.3)
    - REQUIREMENT: Specific technical requirements and constraints
    - COMPONENT: Vehicle parts, systems, and components
    - MEASUREMENT: Dimensions, speeds, forces, pressures, voltages, etc.
    - PROCEDURE: Testing, inspection, and verification procedures
    - MATERIAL: Materials, substances, and material properties
    - SAFETY_REQUIREMENT: Safety-related requirements and constraints
    - PERFORMANCE_SPEC: Performance specifications and limits

# Relationship extraction for rule cross-references
relationship_extraction:
  max_gleanings: 3
  strategy:
    type: graph_intelligence
  llm:
    max_tokens: 3000
    temperature: 0.0
  prompt: |
    You are an expert in Formula SAE engineering regulations. Extract relationships between entities that represent:
    - REFERENCES: When one rule references another rule
    - APPLIES_TO: When a requirement applies to a component
    - SUPERSEDES: When one rule overrides another
    - REQUIRES: When one rule requires another to be satisfied
    - PART_OF: When a rule is part of a larger rule section
    - MEASURES: When a measurement applies to a component
    - MADE_OF: When a component is made of a material
    - TESTED_BY: When a component is tested by a procedure

# Community detection for rule groupings
community_reports:
  max_length: 4000
  strategy:
    type: graph_intelligence
  llm:
    max_tokens: 4000
    temperature: 0.1
  prompt: |
    You are an expert in Formula SAE engineering regulations. Analyze the community of rules and entities to create a comprehensive report that covers:
    - The main theme or focus area of this rule community
    - Key requirements and constraints in this area
    - Important components and systems covered
    - Safety considerations and requirements
    - Cross-references to other rule sections
    - Critical measurements and specifications
    - Testing and inspection procedures

# Global search for high-level queries
global_search:
  max_tokens: 12000
  data_max_tokens: 12000
  map_max_tokens: 1000
  reduce_max_tokens: 2000
  temperature: 0.0
  llm:
    max_tokens: 4000
    temperature: 0.0

# Local search for specific rule queries
local_search:
  max_tokens: 12000
  text_unit_prop: 0.5
  community_prop: 0.1
  conversation_history_max_turns: 5
  top_k_mapped_entities: 10
  top_k_relationships: 10
  temperature: 0.0
  llm:
    max_tokens: 4000
    temperature: 0.0

# Encoding for text processing
encoding_model: cl100k_base

# Skip workflows that aren't needed for rules
skip_workflows: []
```

### Environment Configuration: `.env`

```bash
# OpenAI Configuration
GRAPHRAG_API_KEY=your_openai_api_key_here

# Azure OpenAI (if using Azure)
# GRAPHRAG_API_TYPE=azure
# GRAPHRAG_API_BASE=https://your-resource.openai.azure.com/
# GRAPHRAG_API_VERSION=2024-02-01
# GRAPHRAG_DEPLOYMENT_NAME=your-deployment-name

# Processing Configuration
GRAPHRAG_CONCURRENT_REQUESTS=10
GRAPHRAG_REQUESTS_PER_MINUTE=1000
GRAPHRAG_TOKENS_PER_MINUTE=50000

# Cache and Storage
GRAPHRAG_CACHE_TYPE=file
GRAPHRAG_STORAGE_TYPE=file
```

## Specialized Entity Types for FSAE Rules

### 1. RULE Entities
- **Pattern**: Rule numbers (F.3.2.1, T.7.1, EV.5.4.3)
- **Attributes**: Section, subsection, hierarchy level
- **Relationships**: Parent rules, child rules, references

### 2. COMPONENT Entities
- **Examples**: Chassis, brake system, accumulator, motor
- **Attributes**: Type, location, function
- **Relationships**: Requirements, materials, procedures

### 3. MEASUREMENT Entities
- **Examples**: "1525 mm wheelbase", "48 km/hr", "100 V maximum"
- **Attributes**: Value, unit, tolerance, context
- **Relationships**: Component specifications, test limits

### 4. MATERIAL Entities
- **Examples**: Steel tubing, carbon fiber, aluminum
- **Attributes**: Properties, specifications, standards
- **Relationships**: Component construction, requirements

### 5. SAFETY_REQUIREMENT Entities
- **Examples**: Shutdown circuit, BOTS, roll cage
- **Attributes**: Criticality, testing requirements
- **Relationships**: Safety systems, inspection procedures

## Community Detection Strategy

### Expected Communities

#### 1. Structural Safety Community
- **Rules**: F.5, F.6, F.8 (chassis, frame, protection)
- **Components**: Roll cage, impact protection, structural members
- **Key Relationships**: Material requirements, testing procedures

#### 2. Electrical Safety Community
- **Rules**: EV.7, T.9 (shutdown systems, electrical safety)
- **Components**: Shutdown circuit, BOTS, master switches
- **Key Relationships**: Safety interlocks, voltage requirements

#### 3. Aerodynamic Systems Community
- **Rules**: T.7.* (bodywork and aerodynamic devices)
- **Components**: Wings, undertray, splitter, endplates
- **Key Relationships**: Dimensional limits, mounting requirements

#### 4. Brake Systems Community
- **Rules**: T.3 (brake requirements)
- **Components**: Brake pedal, calipers, rotors, BOTS
- **Key Relationships**: Performance specs, safety requirements

#### 5. Powertrain Community
- **Rules**: IC.*, EV.* (engine and electric systems)
- **Components**: Engine, motor, fuel system, accumulator
- **Key Relationships**: Performance limits, safety systems

## Chunking Strategy

### Rule-Optimized Chunking
```yaml
chunks:
  size: 400  # Accommodate complete rule text
  overlap: 100  # Capture cross-references
  group_by_columns: ["rule_num"]
  strategy: tokens
```

### Rationale:
- **Size 400**: Based on EDA showing average rule length of 193 characters
- **Overlap 100**: Ensures cross-references are captured
- **Group by rule_num**: Maintains rule integrity
- **Token strategy**: Better for LLM processing

## Query Optimization

### Global Search Queries
- "What are the main safety requirements for Formula SAE vehicles?"
- "How do electric vehicle rules differ from internal combustion rules?"
- "What are the structural requirements for chassis design?"

### Local Search Queries
- "What does rule T.7.1.3 require for aerodynamic devices?"
- "What are the brake system requirements in section T.3?"
- "How are accumulator containers regulated in EV rules?"

### DRIFT Search Queries
- "What safety systems are required for electric vehicles and how do they interconnect?"
- "How do material requirements vary across different vehicle components?"
- "What testing procedures are required for structural components?"

## Performance Optimization

### Batch Processing
- Process rules in sections (F, EV, T, etc.) for better parallelization
- Use rule hierarchy for incremental processing
- Cache entity extractions for reuse

### Cost Management
- Use GPT-4-turbo for complex entity extraction
- Use GPT-3.5-turbo for simpler relationship extraction
- Implement request batching for API efficiency

### Quality Assurance
- Validate extracted rule numbers against known patterns
- Check cross-reference accuracy
- Verify community assignments make domain sense

## Expected Output Structure

### Entity Tables
1. **create_final_entities.parquet**
   - ~2000 unique entities across all types
   - Rich descriptions for each rule, component, requirement

2. **create_final_relationships.parquet**
   - ~5000 relationships capturing rule cross-references
   - Component-requirement mappings
   - Hierarchical rule structures

### Community Reports
- 8-12 major communities representing rule sections
- Detailed summaries of each domain area
- Cross-community relationship analysis

### Vector Embeddings
- High-quality embeddings for similarity search
- Optimized for technical terminology
- Support for multi-modal queries

This configuration provides a robust foundation for processing FSAE rules through GraphRAG, optimized for the specific characteristics and requirements of engineering regulation documents.
