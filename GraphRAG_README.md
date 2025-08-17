# Microsoft GraphRAG - Comprehensive Documentation Summary

## Overview

Microsoft GraphRAG is a modular graph-based Retrieval-Augmented Generation (RAG) system that enhances language models' reasoning capabilities over private datasets by constructing knowledge graphs from unstructured text. It enables sophisticated information retrieval and synthesis through entity extraction, relationship mapping, and hierarchical community detection.

## Core Concept

GraphRAG transforms unstructured text into a structured knowledge graph that can be queried using multiple search strategies:
- **Global Search**: Addresses broad questions using community summaries
- **Local Search**: Focuses on specific entities and their relationships  
- **DRIFT Search**: Combines local search with community context for nuanced insights

## Setup and Installation

### Prerequisites
- Python 3.10 to 3.12
- API access to OpenAI or Azure OpenAI

### Installation Steps
```bash
# Install GraphRAG
pip install graphrag

# Create project directory
mkdir -p ./your_project/input

# Initialize GraphRAG project
graphrag init --root ./your_project
```

This generates:
- `.env` file for environment variables
- `settings.yaml` file for configuration

### Configuration Files

#### Environment Variables (`.env`)
```bash
GRAPHRAG_API_KEY=your_api_key
```

For Azure OpenAI, additional variables may be required.

#### Settings Configuration (`settings.yaml`)
Key configuration sections include:
- **Input Settings**: Data source type and location
- **Chunking Parameters**: Text unit size and overlap
- **Model Configuration**: LLM endpoints and credentials
- **Vector Store**: Backend for storing embeddings
- **Workflow Customization**: Custom processing steps

## Data Flow and Workflow

### 1. Indexing Pipeline

#### Phase 1: Document Preprocessing
- **Text Unit Creation**: Documents divided into manageable chunks (~300 tokens)
- **Metadata Extraction**: Preserves document structure and relationships

#### Phase 2: Graph Extraction
- **Entity Extraction**: Identifies people, organizations, concepts, locations
- **Relationship Extraction**: Maps connections between entities
- **Claim Extraction** (Optional): Extracts factual statements with time bounds

#### Phase 3: Graph Construction
- **Knowledge Graph Assembly**: Combines entities and relationships
- **Community Detection**: Uses Leiden algorithm for hierarchical clustering
- **Community Summarization**: Generates summaries for each community

#### Phase 4: Vector Embedding
- **Text Unit Embedding**: Converts text chunks to vector representations
- **Entity Embedding**: Creates embeddings for entity descriptions
- **Community Report Embedding**: Embeds community summaries

### 2. Query Pipeline

#### Search Methods
1. **Global Search**
   - Uses community summaries for broad questions
   - Best for high-level understanding and thematic queries

2. **Local Search**
   - Focuses on specific entities and immediate relationships
   - Best for detailed, specific questions

3. **DRIFT Search**
   - Combines local entity focus with community context
   - Best for nuanced, multi-faceted queries

## Output Data Structure

### Parquet Tables
The indexing process produces structured outputs:

- **`create_final_entities.parquet`**: Entity information with descriptions
- **`create_final_relationships.parquet`**: Relationship mappings between entities
- **`create_final_communities.parquet`**: Community structure and hierarchies
- **`create_final_community_reports.parquet`**: Community summaries and insights
- **`create_final_text_units.parquet`**: Original text chunks with metadata
- **`create_final_claims.parquet`**: Extracted factual claims (if enabled)

### Vector Embeddings
- Stored in configured vector store (LanceDB, Azure AI Search, CosmosDB)
- Enable similarity-based retrieval during queries

## Scalability Considerations

### Large-Scale Processing
1. **Parallel Processing**
   - Distribute workload across multiple processors
   - Implement batch processing for large document sets

2. **Resource Optimization**
   - Monitor memory and storage requirements
   - Optimize chunk sizes for processing efficiency

3. **Configuration Tuning**
   - Adjust `chunk_size` and `overlap` parameters
   - Balance processing time vs. extraction accuracy

### Performance Best Practices
- Use appropriate chunking strategies for document types
- Implement incremental indexing for updated documents
- Monitor API rate limits and costs
- Cache embeddings and intermediate results

## Input Format Support

### Native Formats
- **Text Files**: Plain text documents (.txt)
- **CSV Files**: Structured data with text and metadata columns
- **JSON Files**: Structured documents with defined schema

### PDF Processing
- PDFs not natively supported
- Requires conversion to supported format
- Use PDF extraction tools (e.g., pdfplumber, PyPDF2)

### Input Selection Guidelines
1. **Text Quality**: Choose format with cleanest, most accurate text
2. **Structure Preservation**: JSON best for maintaining hierarchical structure
3. **Metadata Availability**: CSV/JSON better for rich metadata
4. **Processing Complexity**: Plain text simplest to process

## Configuration Options

### Input Configuration
```yaml
input:
  type: "text"  # or "csv", "json"
  file_type: "text"
  base_dir: "./input"
  file_encoding: "utf-8"
```

### Chunking Configuration
```yaml
chunks:
  size: 300
  overlap: 100
  strategy: "tokens"
  group_by: "source"
```

### Model Configuration
```yaml
llm:
  api_key: "${GRAPHRAG_API_KEY}"
  type: "openai_chat"
  model: "gpt-4"
  max_tokens: 4000
  temperature: 0.1

embeddings:
  api_key: "${GRAPHRAG_API_KEY}"
  type: "openai_embedding"
  model: "text-embedding-ada-002"
```

### Community Detection
```yaml
community_detection:
  max_cluster_size: 10
  resolution: 1.0
  seed: 42
```

## Use Cases and Applications

### Domain-Specific Applications
- **Legal Documents**: Contract analysis, regulation compliance
- **Technical Documentation**: API references, system manuals
- **Research Papers**: Literature review, concept mapping
- **Corporate Knowledge**: Policy documents, procedures

### Query Types Supported
- **Exploratory**: "What are the main themes in this corpus?"
- **Specific**: "What does rule F.3.2.1 state?"
- **Comparative**: "How do safety requirements differ between sections?"
- **Analytical**: "What entities are most connected in the network?"

## Best Practices

### Data Preparation
1. **Clean Text**: Remove unnecessary formatting, headers, footers
2. **Consistent Structure**: Maintain uniform document organization
3. **Metadata Enrichment**: Include relevant metadata for better context

### Configuration Optimization
1. **Start Small**: Test with subset of data first
2. **Iterative Tuning**: Adjust parameters based on output quality
3. **Monitor Costs**: Track API usage and optimize accordingly

### Quality Assurance
1. **Validate Extractions**: Review entity and relationship quality
2. **Test Queries**: Verify search results meet expectations
3. **Community Review**: Examine community structure for relevance

## Limitations and Considerations

### Technical Limitations
- Requires external LLM API access
- Processing time scales with document size
- Memory requirements for large graphs

### Quality Considerations
- Extraction quality depends on LLM capabilities
- May struggle with domain-specific terminology
- Requires manual validation of outputs

### Cost Considerations
- API costs scale with document volume
- Multiple passes through LLM for different extractions
- Vector storage costs for large datasets

## Integration with Existing Systems

### API Integration
- RESTful query interface available
- Programmatic access to all outputs
- Custom workflow integration possible

### Export Options
- Parquet files for data analysis
- JSON exports for system integration
- Vector embeddings for similarity search

This comprehensive guide provides the foundation for implementing GraphRAG in your specific use case with FSAE rules documentation.
