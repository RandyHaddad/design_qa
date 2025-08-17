# FSAE Rules GraphRAG Implementation

This directory contains scripts for running Microsoft GraphRAG on the Formula SAE rules dataset.

## 🗂️ Files Overview

- **`preprocess_json.py`** - Converts hierarchical JSON rules to CSV format for GraphRAG
- **`run_graphrag.py`** - Main execution script for the complete GraphRAG pipeline
- **`test_graphrag.py`** - Validation and testing script for GraphRAG results
- **`query_fsae_rules.py`** - Interactive query interface for FSAE rules
- **`README.md`** - This documentation file

## 🚀 Quick Start

### 1. Setup Environment

```bash
# Install dependencies
pip install -r requirements.txt

# Set your OpenAI API key
export GRAPHRAG_API_KEY="your-api-key-here"
```

### 2. Run Complete Pipeline

```bash
cd scripts/graphrag
python run_graphrag.py
```

This will:
- ✅ Set up GraphRAG environment
- ✅ Preprocess FSAE JSON rules 
- ✅ Run GraphRAG indexing
- ✅ Generate knowledge graph
- ✅ Analyze results

### 3. Test Results

```bash
python test_graphrag.py
```

### 4. Query the System

```bash
# Interactive mode
python query_fsae_rules.py --interactive

# Predefined test queries
python query_fsae_rules.py --test

# Single query
python query_fsae_rules.py --query "What are the safety requirements?"
```

## 📋 Detailed Usage

### Data Preprocessing

The preprocessing script converts the hierarchical JSON structure to a flat CSV format suitable for GraphRAG:

```bash
python preprocess_json.py
```

**Input**: `dataset/docs/structured_data.json`
**Output**: `fsae_graphrag/input/fsae_rules.csv`

**Features**:
- Preserves rule hierarchy as metadata
- Extracts rule numbers, titles, and content
- Creates enhanced text with context
- Validates data quality

### GraphRAG Execution

The main execution script handles the complete pipeline:

```bash
# Full pipeline
python run_graphrag.py

# Preprocessing only
python run_graphrag.py --preprocess-only

# Indexing only (if data already preprocessed)
python run_graphrag.py --index-only

# Custom project directory
python run_graphrag.py --project-dir custom_fsae_graphrag
```

**Configuration**:
- Optimized for engineering regulations
- Specialized entity types for FSAE rules
- Enhanced relationship extraction
- Rule-specific community detection

### Testing and Validation

```bash
# Complete validation
python test_graphrag.py

# Analyze specific components
python test_graphrag.py --entities-only
python test_graphrag.py --relationships-only
python test_graphrag.py --communities-only
```

**Validation includes**:
- Output file verification
- Entity extraction analysis
- Relationship mapping quality
- Community structure review

### Querying FSAE Rules

```bash
# Interactive query mode
python query_fsae_rules.py --interactive

# Run test queries
python query_fsae_rules.py --test

# Single query with automatic type detection
python query_fsae_rules.py --query "What are brake requirements?"

# Force global search
python query_fsae_rules.py --query "Safety overview" --type global

# Force local search  
python query_fsae_rules.py --query "Rule T.7.1.3" --type local
```

**Query Types**:
- **Global Search**: Thematic questions, overviews, comparisons
- **Local Search**: Specific rules, detailed requirements
- **Auto Detection**: Automatically chooses best search type

## 🎯 Expected Results

### Entity Extraction
- **~500-800 entities** extracted from FSAE rules
- **Entity Types**:
  - RULE_SECTION (GR, F, T, EV, IC)
  - RULE_SUBSECTION (T.7, F.3.2)  
  - SPECIFIC_RULE (T.7.1.3, F.3.2.1)
  - COMPONENT (chassis, brake system, accumulator)
  - REQUIREMENT (safety specs, measurements)
  - MATERIAL (steel, carbon fiber)
  - PROCEDURE (testing, inspection)

### Relationship Mapping
- **~1000-2000 relationships** between entities
- **Relationship Types**:
  - PARENT_OF / BELONGS_TO (rule hierarchy)
  - REFERENCES (cross-references)
  - APPLIES_TO (requirements → components)
  - REQUIRES (dependencies)
  - TESTED_BY (components → procedures)

### Community Detection
- **8-12 communities** representing major rule areas:
  - Structural Safety (F.5, F.6, F.8)
  - Electrical Safety (EV.7, T.9)
  - Aerodynamic Systems (T.7.*)
  - Brake Systems (T.3)
  - Powertrain (IC.*, EV.*)
  - Technical Inspection (IN.*)

## ⚙️ Configuration

### GraphRAG Settings (`fsae_graphrag/settings.yaml`)

Key optimizations for FSAE rules:
- **Chunk size**: 400 tokens (accommodates complete rules)
- **Overlap**: 100 tokens (captures cross-references)
- **Entity types**: Specialized for engineering regulations
- **Temperature**: 0.1 (precise extraction)
- **Model**: GPT-4-turbo-preview for quality

### Environment Variables (`.env`)

```bash
# Required
GRAPHRAG_API_KEY=your_openai_api_key

# Optional performance tuning
GRAPHRAG_CONCURRENT_REQUESTS=10
GRAPHRAG_REQUESTS_PER_MINUTE=1000
GRAPHRAG_TOKENS_PER_MINUTE=50000
```

## 🧪 Sample Queries

### Global Search (Thematic)
- "What are the main safety requirements for Formula SAE vehicles?"
- "How do electric vehicle rules differ from internal combustion rules?"
- "What materials are approved for chassis construction?"
- "What are the technical inspection procedures?"

### Local Search (Specific)
- "What does rule T.7.1.3 require for aerodynamic devices?"
- "What is the minimum wheelbase requirement?"
- "What does rule F.3.2.1 specify about tubing requirements?"
- "What are the voltage limits for electric vehicles?"

### Complex Queries
- "What safety systems are required for electric vehicles and how do they interconnect?"
- "How do material requirements vary across different vehicle components?"
- "What testing procedures are required for structural components?"

## 🔧 Troubleshooting

### Common Issues

**1. API Key Not Set**
```bash
export GRAPHRAG_API_KEY="your-key-here"
# or add to .env file
```

**2. Missing Dependencies**
```bash
pip install graphrag pandas pyyaml
```

**3. Input File Not Found**
```bash
# Ensure structured_data.json exists
ls dataset/docs/structured_data.json
```

**4. GraphRAG Import Error**
```bash
pip install --upgrade graphrag
```

**5. Memory Issues (Large Dataset)**
```bash
# Reduce concurrent requests in settings.yaml
concurrent_requests: 5
```

### Validation Failures

If entity extraction quality is low:
1. Check rule text quality in preprocessing
2. Adjust entity extraction prompt
3. Increase max_gleanings parameter
4. Review chunk size and overlap

If relationship mapping is poor:
1. Validate cross-reference patterns
2. Enhance relationship extraction prompt
3. Check for rule hierarchy preservation
4. Review parent-child mappings

## 📊 Performance Metrics

### Expected Processing Times
- **Preprocessing**: 1-2 minutes
- **GraphRAG Indexing**: 15-30 minutes (depending on API limits)
- **Query Response**: 5-15 seconds per query

### Cost Estimates
- **Initial Indexing**: $10-30 (depending on rule count and model)
- **Query Costs**: $0.10-0.50 per query
- **Daily Usage**: $5-20 (moderate query volume)

### Quality Targets
- **Entity Extraction Accuracy**: >90%
- **Relationship Mapping Accuracy**: >85%
- **Query Response Relevance**: >80%
- **Community Coherence**: Manual validation required

## 🔄 Updates and Maintenance

### Adding New Rules
1. Update `structured_data.json` with new rules
2. Run preprocessing: `python preprocess_json.py`
3. Run incremental indexing: `python run_graphrag.py --index-only`

### Configuration Tuning
1. Modify `settings.yaml` based on results
2. Re-run indexing to apply changes
3. Validate with test queries

### Performance Optimization
1. Monitor API usage and costs
2. Adjust concurrent requests based on limits
3. Cache frequent query results
4. Optimize chunk sizes for rule structure

## 📚 Further Reading

- [Microsoft GraphRAG Documentation](https://microsoft.github.io/graphrag/)
- [GraphRAG Configuration Guide](https://microsoft.github.io/graphrag/config/yaml/)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [FSAE Rules Documentation](../docs/FSAE_Rules_2024_V1.pdf)
