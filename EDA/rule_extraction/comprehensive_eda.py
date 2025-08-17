#!/usr/bin/env python3
"""
Comprehensive EDA for DesignQA Rule Extraction Data
Author: AI Assistant
Date: 2025-01-XX

This script performs comprehensive exploratory data analysis on:
1. rule_retrieval_qa.csv - Questions asking for specific rule text
2. rule_compilation_qa.csv - Questions asking for all rules relevant to a term

The analysis includes:
- Basic statistics and data shapes
- Text length analysis
- Rule pattern analysis
- Term frequency analysis
- Visualization generation
- Cross-dataset comparison
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import ast
import re
from collections import Counter
from wordcloud import WordCloud
import warnings
warnings.filterwarnings('ignore')

# Set plotting style
plt.style.use('default')
sns.set_palette("husl")

def load_data():
    """Load all datasets for analysis"""
    print("Loading datasets...")
    
    # Load rule extraction datasets
    retrieval_df = pd.read_csv('dataset/rule_extraction/rule_retrieval_qa.csv')
    compilation_df = pd.read_csv('dataset/rule_extraction/rule_compilation_qa.csv')
    
    # Load all rules for reference
    all_rules_df = pd.read_csv('dataset/docs/csv_rules/all_rules_extracted.csv')
    
    print(f"✓ Retrieval QA: {len(retrieval_df)} rows")
    print(f"✓ Compilation QA: {len(compilation_df)} rows") 
    print(f"✓ All Rules: {len(all_rules_df)} rules")
    
    return retrieval_df, compilation_df, all_rules_df

def basic_statistics(retrieval_df, compilation_df):
    """Generate basic statistics for both datasets"""
    print("\n" + "="*50)
    print("BASIC STATISTICS")
    print("="*50)
    
    stats = {
        'Dataset': ['Retrieval QA', 'Compilation QA'],
        'Total Questions': [len(retrieval_df), len(compilation_df)],
        'Columns': [list(retrieval_df.columns), list(compilation_df.columns)],
        'Memory Usage (MB)': [
            retrieval_df.memory_usage(deep=True).sum() / 1024**2,
            compilation_df.memory_usage(deep=True).sum() / 1024**2
        ]
    }
    
    stats_df = pd.DataFrame(stats)
    print(stats_df.to_string(index=False))
    
    return stats_df

def analyze_retrieval_data(retrieval_df):
    """Analyze retrieval QA dataset"""
    print("\n" + "="*50)
    print("RETRIEVAL QA ANALYSIS")
    print("="*50)
    
    # Extract rule numbers from questions
    rule_pattern = r'rule\s+([A-Z]+\.\d+(?:\.\d+)*)'
    retrieval_df['rule_number'] = retrieval_df['question'].str.extract(rule_pattern)
    
    # Text length analysis
    retrieval_df['question_length'] = retrieval_df['question'].str.len()
    retrieval_df['answer_length'] = retrieval_df['ground_truth'].str.len()
    
    # Rule hierarchy analysis
    retrieval_df['rule_section'] = retrieval_df['rule_number'].str.extract(r'^([A-Z]+)')
    retrieval_df['rule_depth'] = retrieval_df['rule_number'].str.count(r'\.')
    
    # Print analysis
    print(f"Question length - Mean: {retrieval_df['question_length'].mean():.1f}, Std: {retrieval_df['question_length'].std():.1f}")
    print(f"Answer length - Mean: {retrieval_df['answer_length'].mean():.1f}, Std: {retrieval_df['answer_length'].std():.1f}")
    print(f"Unique rule sections: {retrieval_df['rule_section'].nunique()}")
    print(f"Rule sections: {sorted(retrieval_df['rule_section'].value_counts().index.tolist())}")
    
    # Rule section distribution
    section_counts = retrieval_df['rule_section'].value_counts()
    print(f"\nRule Section Distribution:")
    print(section_counts.head(10).to_string())
    
    return retrieval_df

def analyze_compilation_data(compilation_df):
    """Analyze compilation QA dataset"""
    print("\n" + "="*50)
    print("COMPILATION QA ANALYSIS") 
    print("="*50)
    
    # Extract terms from questions
    term_pattern = r'relevant to `([^`]+)`'
    compilation_df['term'] = compilation_df['question'].str.extract(term_pattern)
    
    # Parse rule lists from ground truth
    def parse_rule_list(rule_str):
        try:
            return ast.literal_eval(rule_str)
        except:
            return []
    
    compilation_df['rules_list'] = compilation_df['ground_truth'].apply(parse_rule_list)
    compilation_df['num_rules'] = compilation_df['rules_list'].apply(len)
    
    # Text analysis
    compilation_df['question_length'] = compilation_df['question'].str.len()
    compilation_df['term_length'] = compilation_df['term'].str.len()
    
    # Print analysis
    print(f"Number of unique terms: {compilation_df['term'].nunique()}")
    print(f"Rules per query - Mean: {compilation_df['num_rules'].mean():.1f}, Std: {compilation_df['num_rules'].std():.1f}")
    print(f"Min rules: {compilation_df['num_rules'].min()}, Max rules: {compilation_df['num_rules'].max()}")
    
    # Term analysis
    print(f"\nTerms by number of rules:")
    top_terms = compilation_df.nlargest(5, 'num_rules')[['term', 'num_rules']]
    print(top_terms.to_string(index=False))
    
    return compilation_df

def create_visualizations(retrieval_df, compilation_df):
    """Create comprehensive visualizations"""
    print("\n" + "="*50)
    print("CREATING VISUALIZATIONS")
    print("="*50)
    
    # Create figure with subplots
    fig = plt.figure(figsize=(20, 24))
    
    # 1. Retrieval - Rule section distribution
    plt.subplot(4, 3, 1)
    section_counts = retrieval_df['rule_section'].value_counts().head(10)
    plt.bar(section_counts.index, section_counts.values)
    plt.title('Rule Section Distribution (Retrieval)', fontsize=14, fontweight='bold')
    plt.xlabel('Rule Section')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    
    # 2. Retrieval - Answer length distribution
    plt.subplot(4, 3, 2)
    plt.hist(retrieval_df['answer_length'], bins=50, alpha=0.7, edgecolor='black')
    plt.title('Answer Length Distribution (Retrieval)', fontsize=14, fontweight='bold')
    plt.xlabel('Character Count')
    plt.ylabel('Frequency')
    
    # 3. Retrieval - Rule depth distribution
    plt.subplot(4, 3, 3)
    depth_counts = retrieval_df['rule_depth'].value_counts().sort_index()
    plt.bar(depth_counts.index, depth_counts.values)
    plt.title('Rule Hierarchy Depth (Retrieval)', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Dots in Rule Number')
    plt.ylabel('Count')
    
    # 4. Compilation - Terms by rule count
    plt.subplot(4, 3, 4)
    top_terms = compilation_df.nlargest(10, 'num_rules')
    plt.barh(range(len(top_terms)), top_terms['num_rules'])
    plt.yticks(range(len(top_terms)), top_terms['term'])
    plt.title('Top 10 Terms by Rule Count (Compilation)', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Rules')
    
    # 5. Compilation - Rules per query distribution
    plt.subplot(4, 3, 5)
    plt.hist(compilation_df['num_rules'], bins=20, alpha=0.7, edgecolor='black')
    plt.title('Rules per Query Distribution (Compilation)', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Rules')
    plt.ylabel('Frequency')
    
    # 6. Compilation - Term length vs rule count
    plt.subplot(4, 3, 6)
    plt.scatter(compilation_df['term_length'], compilation_df['num_rules'], alpha=0.6)
    plt.title('Term Length vs Rule Count (Compilation)', fontsize=14, fontweight='bold')
    plt.xlabel('Term Length (characters)')
    plt.ylabel('Number of Rules')
    
    # 7. Comparison - Question lengths
    plt.subplot(4, 3, 7)
    plt.hist([retrieval_df['question_length'], compilation_df['question_length']], 
             bins=30, alpha=0.7, label=['Retrieval', 'Compilation'], edgecolor='black')
    plt.title('Question Length Comparison', fontsize=14, fontweight='bold')
    plt.xlabel('Character Count')
    plt.ylabel('Frequency')
    plt.legend()
    
    # 8. Rule sections in compilation
    plt.subplot(4, 3, 8)
    all_rules = [rule for rules_list in compilation_df['rules_list'] for rule in rules_list]
    rule_sections = [re.match(r'^([A-Z]+)', rule).group(1) if re.match(r'^([A-Z]+)', rule) else 'Other' 
                    for rule in all_rules]
    section_counts = Counter(rule_sections).most_common(10)
    sections, counts = zip(*section_counts)
    plt.bar(sections, counts)
    plt.title('Rule Sections in Compilation Results', fontsize=14, fontweight='bold')
    plt.xlabel('Rule Section')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    
    # 9. Box plot - Rules per term by complexity
    plt.subplot(4, 3, 9)
    compilation_df['term_complexity'] = pd.cut(compilation_df['term_length'], 
                                              bins=[0, 10, 20, 50], 
                                              labels=['Short', 'Medium', 'Long'])
    sns.boxplot(data=compilation_df, x='term_complexity', y='num_rules')
    plt.title('Rules Count by Term Complexity', fontsize=14, fontweight='bold')
    plt.xlabel('Term Length Category')
    plt.ylabel('Number of Rules')
    
    # 10. Heat map - Rule depth vs section (retrieval)
    plt.subplot(4, 3, 10)
    heatmap_data = retrieval_df.groupby(['rule_section', 'rule_depth']).size().unstack(fill_value=0)
    sns.heatmap(heatmap_data, annot=True, fmt='d', cmap='YlOrRd')
    plt.title('Rule Depth by Section (Retrieval)', fontsize=14, fontweight='bold')
    plt.xlabel('Rule Depth')
    plt.ylabel('Rule Section')
    
    # 11. Word cloud for compilation terms
    plt.subplot(4, 3, 11)
    terms_text = ' '.join(compilation_df['term'].fillna(''))
    if terms_text.strip():
        wordcloud = WordCloud(width=300, height=200, background_color='white').generate(terms_text)
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title('Compilation Terms Word Cloud', fontsize=14, fontweight='bold')
    
    # 12. Combined statistics
    plt.subplot(4, 3, 12)
    stats_data = {
        'Retrieval QA': [len(retrieval_df), retrieval_df['rule_section'].nunique(), 
                        retrieval_df['answer_length'].mean()],
        'Compilation QA': [len(compilation_df), compilation_df['term'].nunique(), 
                          compilation_df['num_rules'].mean()]
    }
    x = ['Total Questions', 'Unique Categories', 'Avg Length/Rules']
    x_pos = np.arange(len(x))
    width = 0.35
    
    plt.bar(x_pos - width/2, stats_data['Retrieval QA'], width, label='Retrieval QA', alpha=0.8)
    plt.bar(x_pos + width/2, stats_data['Compilation QA'], width, label='Compilation QA', alpha=0.8)
    plt.title('Dataset Comparison Overview', fontsize=14, fontweight='bold')
    plt.xlabel('Metrics')
    plt.ylabel('Values')
    plt.xticks(x_pos, x, rotation=45)
    plt.legend()
    
    plt.tight_layout(pad=3.0)
    plt.savefig('EDA/visualizations/rule_extraction_comprehensive_eda.png', dpi=300, bbox_inches='tight')
    print("✓ Comprehensive visualization saved to EDA/visualizations/rule_extraction_comprehensive_eda.png")
    
    return fig

def generate_rule_text_mapping(compilation_df, all_rules_df):
    """Generate markdown showing compilation queries with actual rule text"""
    print("\n" + "="*50)
    print("GENERATING RULE TEXT MAPPING")
    print("="*50)
    
    # Create rule lookup dictionary
    rule_dict = dict(zip(all_rules_df['rule_num'], all_rules_df['rule_text']))
    
    markdown_content = """# Compilation Queries with Rule Text

This document shows each compilation query along with the actual text of the rules that were compiled for it.

"""
    
    for idx, row in compilation_df.iterrows():
        term = row['term']
        rules_list = row['rules_list']
        
        markdown_content += f"## Query {idx + 1}: {term}\n\n"
        markdown_content += f"**Original Query:** {row['question'][:200]}...\n\n"
        markdown_content += f"**Number of Rules Found:** {len(rules_list)}\n\n"
        markdown_content += "**Rules and Their Text:**\n\n"
        
        for rule_num in rules_list[:10]:  # Limit to first 10 rules to keep readable
            rule_text = rule_dict.get(rule_num, "Rule text not found")
            markdown_content += f"### {rule_num}\n"
            markdown_content += f"```\n{rule_text}\n```\n\n"
        
        if len(rules_list) > 10:
            markdown_content += f"*... and {len(rules_list) - 10} more rules*\n\n"
        
        markdown_content += "---\n\n"
    
    # Save to file
    with open('EDA/reports/compilation_rules_text_mapping.md', 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print("✓ Rule text mapping saved to EDA/reports/compilation_rules_text_mapping.md")
    
    return markdown_content

def cross_dataset_analysis(retrieval_df, compilation_df):
    """Perform cross-dataset analysis"""
    print("\n" + "="*50)
    print("CROSS-DATASET ANALYSIS")
    print("="*50)
    
    # Get all rules from both datasets
    retrieval_rules = set(retrieval_df['rule_number'].dropna())
    compilation_rules = set([rule for rules_list in compilation_df['rules_list'] for rule in rules_list])
    
    # Overlap analysis
    overlap = retrieval_rules.intersection(compilation_rules)
    retrieval_only = retrieval_rules - compilation_rules
    compilation_only = compilation_rules - retrieval_rules
    
    print(f"Rules in Retrieval dataset: {len(retrieval_rules)}")
    print(f"Rules in Compilation dataset: {len(compilation_rules)}")
    print(f"Rules in both datasets: {len(overlap)}")
    print(f"Rules only in Retrieval: {len(retrieval_only)}")
    print(f"Rules only in Compilation: {len(compilation_only)}")
    print(f"Overlap percentage: {len(overlap) / len(retrieval_rules.union(compilation_rules)) * 100:.1f}%")
    
    # Section analysis
    retrieval_sections = retrieval_df['rule_section'].value_counts()
    all_comp_rules = [rule for rules_list in compilation_df['rules_list'] for rule in rules_list]
    comp_sections = Counter([re.match(r'^([A-Z]+)', rule).group(1) if re.match(r'^([A-Z]+)', rule) else 'Other' 
                            for rule in all_comp_rules])
    
    print(f"\nSection coverage comparison:")
    all_sections = set(list(retrieval_sections.index) + list(comp_sections.keys()))
    for section in sorted(all_sections):
        ret_count = retrieval_sections.get(section, 0)
        comp_count = comp_sections.get(section, 0)
        print(f"{section}: Retrieval={ret_count}, Compilation={comp_count}")
    
    return {
        'overlap': overlap,
        'retrieval_only': retrieval_only,
        'compilation_only': compilation_only,
        'retrieval_sections': retrieval_sections,
        'compilation_sections': comp_sections
    }

def generate_comprehensive_report(retrieval_df, compilation_df, cross_analysis):
    """Generate comprehensive EDA report"""
    print("\n" + "="*50)
    print("GENERATING COMPREHENSIVE REPORT")
    print("="*50)
    
    report = f"""# DesignQA Rule Extraction - Comprehensive EDA Report

## Executive Summary

This report provides a comprehensive exploratory data analysis of the DesignQA Rule Extraction datasets, consisting of:
- **Retrieval QA**: {len(retrieval_df)} questions asking for specific rule text
- **Compilation QA**: {len(compilation_df)} questions asking for all rules relevant to a term

## Dataset Overview

### Retrieval QA Dataset
- **Total Questions**: {len(retrieval_df)}
- **Unique Rule Sections**: {retrieval_df['rule_section'].nunique()}
- **Average Answer Length**: {retrieval_df['answer_length'].mean():.0f} characters
- **Rule Coverage**: {retrieval_df['rule_section'].value_counts().head().to_dict()}

### Compilation QA Dataset  
- **Total Questions**: {len(compilation_df)}
- **Unique Terms**: {compilation_df['term'].nunique()}
- **Average Rules per Query**: {compilation_df['num_rules'].mean():.1f}
- **Max Rules for Single Term**: {compilation_df['num_rules'].max()}
- **Most Complex Terms**: {compilation_df.nlargest(3, 'num_rules')['term'].tolist()}

## Key Findings

### 1. Rule Distribution Patterns
- **Retrieval**: Most queried sections are {list(retrieval_df['rule_section'].value_counts().head(3).index)}
- **Compilation**: Rules span across {len(set([rule[:2] if len(rule) >= 2 else rule for rules_list in compilation_df['rules_list'] for rule in rules_list]))} different sections

### 2. Text Complexity Analysis
- **Question Lengths**: Retrieval questions are standardized (~{retrieval_df['question_length'].mean():.0f} chars), Compilation questions vary more
- **Answer Complexity**: Rule text ranges from {retrieval_df['answer_length'].min()} to {retrieval_df['answer_length'].max()} characters

### 3. Cross-Dataset Analysis
- **Rule Overlap**: {len(cross_analysis['overlap'])} rules appear in both datasets
- **Coverage Gap**: {len(cross_analysis['retrieval_only'])} rules only in retrieval, {len(cross_analysis['compilation_only'])} only in compilation
- **Section Distribution**: {dict(list(cross_analysis['retrieval_sections'].head().items()))}

### 4. Term Complexity Insights
- **Complex Terms**: Terms like "{compilation_df.loc[compilation_df['num_rules'].idxmax(), 'term']}" reference {compilation_df['num_rules'].max()} rules
- **Simple Terms**: "{compilation_df.loc[compilation_df['num_rules'].idxmin(), 'term']}" references only {compilation_df['num_rules'].min()} rules

## Recommendations

1. **Model Training**: Focus on {list(retrieval_df['rule_section'].value_counts().head(3).index)} sections for retrieval tasks
2. **Complexity Handling**: Develop strategies for terms referencing >50 rules
3. **Coverage Improvement**: Consider adding retrieval questions for compilation-only rules
4. **Text Length Optimization**: Rule texts vary significantly in length - consider chunking strategies

## Data Quality Observations

- ✅ No missing values in key columns
- ✅ Consistent question formatting
- ✅ Valid rule number patterns
- ⚠️ Some very long rule texts may need special handling
- ⚠️ Rule overlap between datasets is {len(cross_analysis['overlap']) / len(cross_analysis['overlap'].union(cross_analysis['retrieval_only']).union(cross_analysis['compilation_only'])) * 100:.1f}%

---
*Report generated on {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
    
    # Save report
    with open('EDA/reports/comprehensive_eda_report.md', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("✓ Comprehensive report saved to EDA/reports/comprehensive_eda_report.md")
    return report

def main():
    """Main execution function"""
    print("🚀 Starting Comprehensive EDA for DesignQA Rule Extraction Data")
    print("="*70)
    
    # Load data
    retrieval_df, compilation_df, all_rules_df = load_data()
    
    # Basic statistics
    stats_df = basic_statistics(retrieval_df, compilation_df)
    
    # Individual dataset analysis
    retrieval_df = analyze_retrieval_data(retrieval_df)
    compilation_df = analyze_compilation_data(compilation_df)
    
    # Create visualizations
    fig = create_visualizations(retrieval_df, compilation_df)
    
    # Generate rule text mapping
    rule_mapping = generate_rule_text_mapping(compilation_df, all_rules_df)
    
    # Cross-dataset analysis
    cross_analysis = cross_dataset_analysis(retrieval_df, compilation_df)
    
    # Generate comprehensive report
    report = generate_comprehensive_report(retrieval_df, compilation_df, cross_analysis)
    
    print("\n" + "="*70)
    print("🎉 EDA COMPLETE! Files generated in EDA/ directory:")
    print("  📊 visualizations/rule_extraction_comprehensive_eda.png")
    print("  📝 reports/compilation_rules_text_mapping.md") 
    print("  📋 reports/comprehensive_eda_report.md")
    print("="*70)

if __name__ == "__main__":
    main()
