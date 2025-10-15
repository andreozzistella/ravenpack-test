#!/usr/bin/env python3

import sys
from pathlib import Path

# Add current directory to sys.path
sys.path.insert(0, str(Path(__file__).parent))

from rt_feed_analyzer import RTFeedAnalyzer
from reporter import AnalysisReporter


def main():
    filepath = 'data/rt-feed-record'
    
    try:
        analyzer = RTFeedAnalyzer(filepath)
        analyzer.load_and_analyze()
        
        distinct_stories = analyzer.count_distinct_stories()
        missing_analytics = analyzer.detect_missing_analytics()
        validation_report = analyzer.get_entity_id_validation_report()
        
        AnalysisReporter.generate_report(
            total_lines=analyzer.total_lines,
            distinct_stories=distinct_stories,
            missing_analytics=missing_analytics,
            validation_report=validation_report,
            documents=analyzer.documents
        )
        
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        print(f"Usage: python {sys.argv[0]} [filepath]")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
