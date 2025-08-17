# LLM Generalization Instructions for Rule Compilation

## Context
You are helping to find all rules relevant to a given term in a structured engineering rulebook. The rulebook is organized hierarchically with rule numbers like "T.7.1.2" and contains cross-references between rules.

## Your Task
Given a query term and a sample of the structured data, generate Python code that will:
1. Search for rules containing the term (including synonyms)
2. Find all subrules of matching rules
3. Extract and include any rule numbers referenced in the text
4. Return a deduplicated list of relevant rule numbers

## Input Format
You will receive:
- **Query term**: The term to search for (may contain synonyms separated by "/")
- **Structured data sample**: JSON excerpt showing the rule structure
- **Available functions**: Description of helper functions you can use

## Output Format
Return only valid Python code that:
- Takes the term and structured data as input
- Returns a sorted list of relevant rule numbers
- Uses the provided helper functions where appropriate
- Handles edge cases gracefully

## Example Logic to Consider
1. **Direct text matching**: Find rules whose text contains the term (case-insensitive)
2. **Synonym handling**: Split terms by "/" and search for each variant
3. **Hierarchical expansion**: Include all subrules of matching rules
4. **Cross-reference following**: Extract rule numbers mentioned in text and include them
5. **Deduplication**: Remove duplicate rule numbers from final results

## Constraints
- Stay focused on the specific term - avoid over-generalization
- Preserve the hierarchical structure of rule numbering
- Handle null/empty text fields gracefully
- Return rule numbers only, not full text

## Advanced Considerations
- Consider semantic similarity beyond exact text matching
- Look for related technical terms and abbreviations
- Handle plurals and word variations
- Consider context and domain-specific meanings

---

TODO: This instruction template needs discussion on:
1. How much flexibility to give the LLM vs. strict constraints
2. Whether to include few-shot examples
3. How to handle safety/validation of generated code
4. Integration with the existing regex-based approach
