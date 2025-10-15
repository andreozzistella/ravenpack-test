"""
Report generation for RT Feed analysis results.
"""

from typing import Dict, List


class AnalysisReporter:
    """Generates formatted analysis reports."""
    
    @staticmethod
    def generate_report(
        total_lines: int,
        distinct_stories: int,
        missing_analytics: Dict[str, List[int]],
        validation_report: Dict,
        documents: Dict
    ):
        """
        Generate and print a comprehensive analysis report.
        
        Args:
            total_lines: Total records processed
            distinct_stories: Number of distinct documents
            missing_analytics: Dictionary of documents with missing analytics
            validation_report: Entity ID validation report
            documents: Document data dictionary
        """
        print("\n" + "="*80)
        print("RT FEED DATA ANALYSIS REPORT")
        print("="*80)
        
        AnalysisReporter._print_story_count(distinct_stories)
        AnalysisReporter._print_missing_analytics(missing_analytics, documents)
        AnalysisReporter._print_entity_validation(validation_report)
        AnalysisReporter._print_summary(
            total_lines,
            distinct_stories,
            len(missing_analytics),
            validation_report['invalid_count']
        )
    
    @staticmethod
    def _print_story_count(distinct_stories: int):
        """Print distinct story count section."""
        print(f"\n1. DISTINCT STORIES COUNT")
        print(f"   Total distinct stories (unique RP_DOCUMENT_ID): {distinct_stories}")
    
    @staticmethod
    def _print_missing_analytics(missing_analytics: Dict, documents: Dict):
        """Print missing analytics detection section."""
        print(f"\n2. MISSING ANALYTICS DETECTION")
        
        if missing_analytics:
            print(f"   Found {len(missing_analytics)} stories with missing analytics:")
            print()
            
            for doc_id, missing_indices in list(missing_analytics.items())[:10]:
                expected = documents[doc_id]['expected_count']
                received = len(documents[doc_id]['received_indices'])
                print(f"   Document: {doc_id}")
                print(f"   - Expected: {expected} analytics, Received: {received}")
                print(f"   - Missing indices: {missing_indices}")
                print()
            
            if len(missing_analytics) > 10:
                print(f"   ... and {len(missing_analytics) - 10} more documents with missing analytics")
        else:
            print("   ✓ No missing analytics detected! All stories have complete records.")
    
    @staticmethod
    def _print_entity_validation(validation_report: Dict):
        """Print entity ID validation section."""
        print(f"\n3. RP_ENTITY_ID FORMAT VALIDATION")
        print(f"   Expected format: {validation_report['format_pattern']}")
        print(f"   Total entity IDs checked: {validation_report['total_checked']}")
        print(f"   Invalid entity IDs found: {validation_report['invalid_count']}")
        
        if validation_report['invalid_count'] > 0:
            print(f"\n   Invalid RP_ENTITY_ID entries (first 10):")
            for line_num, doc_id, entity_id in validation_report['invalid_entries'][:10]:
                print(f"   - Line {line_num}: '{entity_id}' in document {doc_id}")
            
            if validation_report['invalid_count'] > 10:
                remaining = validation_report['invalid_count'] - 10
                print(f"   ... and {remaining} more invalid entries")
        else:
            print("   ✓ All entity IDs conform to expected format!")
    
    @staticmethod
    def _print_summary(
        total_lines: int,
        distinct_docs: int,
        missing_count: int,
        invalid_count: int
    ):
        """Print summary statistics section."""
        print(f"\n" + "-"*80)
        print("SUMMARY STATISTICS")
        print("-"*80)
        print(f"Total records processed: {total_lines}")
        print(f"Distinct documents: {distinct_docs}")
        print(f"Documents with missing analytics: {missing_count}")
        print(f"Invalid entity ID formats: {invalid_count}")
        print("="*80 + "\n")

