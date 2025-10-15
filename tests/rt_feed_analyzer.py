"""
RT Feed Data Analyzer core functionality.
"""

import json
from collections import defaultdict
from typing import Dict, List, Tuple

from validators import EntityIDValidator, MissingAnalyticsDetector


class RTFeedAnalyzer:
    
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.documents: Dict[str, Dict] = defaultdict(lambda: {
            'expected_count': None,
            'received_indices': set(),
            'entity_ids': []
        })
        self.total_lines = 0
        self.invalid_entity_ids: List[Tuple[int, str, str]] = []
    
    def load_and_analyze(self):
        print(f"Loading data from: {self.filepath}")
        
        with open(self.filepath, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                self.total_lines += 1
                
                try:
                    record = json.loads(line.strip())
                    self._process_record(record, line_num)
                    
                except json.JSONDecodeError as e:
                    print(f"Warning: Invalid JSON at line {line_num}: {e}")
                except Exception as e:
                    print(f"Warning: Error processing line {line_num}: {e}")
        
        print(f"Loaded {self.total_lines} records")
    
    def _process_record(self, record: dict, line_num: int):
        doc_id = record.get('RP_DOCUMENT_ID')
        record_index = record.get('DOCUMENT_RECORD_INDEX')
        record_count = record.get('DOCUMENT_RECORD_COUNT')
        entity_id = record.get('RP_ENTITY_ID')
        
        if doc_id:
            self.documents[doc_id]['received_indices'].add(record_index)
            
            if self.documents[doc_id]['expected_count'] is None:
                self.documents[doc_id]['expected_count'] = record_count
            
            if entity_id:
                self.documents[doc_id]['entity_ids'].append(entity_id)
                if not EntityIDValidator.validate(entity_id):
                    self.invalid_entity_ids.append((line_num, doc_id, entity_id))
    
    def count_distinct_stories(self) -> int:
        return len(self.documents)
    
    def detect_missing_analytics(self) -> Dict[str, List[int]]:
        return MissingAnalyticsDetector.analyze_documents(self.documents)
    
    def get_entity_id_validation_report(self) -> Dict:
        total_entity_ids = sum(len(doc['entity_ids']) for doc in self.documents.values())
        
        return {
            'total_checked': total_entity_ids,
            'invalid_count': len(self.invalid_entity_ids),
            'invalid_entries': self.invalid_entity_ids,
            'format_pattern': EntityIDValidator.get_format_description()
        }

