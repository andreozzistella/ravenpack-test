"""
Validation functions for RT Feed data quality checks.
"""

import re
from typing import Dict, List, Tuple, Set


class EntityIDValidator:
    """Validates RP_ENTITY_ID format compliance."""
    
    PATTERN = re.compile(r'^[0-9A-Z]{6}$')
    
    @classmethod
    def validate(cls, entity_id: str) -> bool:
        """
        Validate RP_ENTITY_ID format.
        
        Expected format: 6-character alphanumeric (base36 encoding)
        Valid characters: 0-9 and A-Z
        
        Args:
            entity_id: The entity ID to validate
            
        Returns:
            True if valid, False otherwise
        """
        return bool(cls.PATTERN.match(entity_id))
    
    @staticmethod
    def get_format_description() -> str:
        """Return human-readable format description."""
        return '6-character alphanumeric (0-9, A-Z)'


class MissingAnalyticsDetector:
    """Detects missing analytics in document records."""
    
    @staticmethod
    def detect_missing_indices(
        expected_count: int,
        received_indices: Set[int]
    ) -> List[int]:
        """
        Find missing indices in a document's analytics.
        
        Args:
            expected_count: Total number of expected analytics
            received_indices: Set of received indices
            
        Returns:
            Sorted list of missing indices
        """
        if not expected_count:
            return []
            
        expected_indices = set(range(1, expected_count + 1))
        missing = expected_indices - received_indices
        
        return sorted(missing)
    
    @staticmethod
    def analyze_documents(documents: Dict) -> Dict[str, List[int]]:
        """
        Analyze all documents for missing analytics.
        
        Args:
            documents: Dictionary of document data
            
        Returns:
            Dictionary mapping document IDs to lists of missing indices
        """
        missing_analytics = {}
        
        for doc_id, doc_data in documents.items():
            expected_count = doc_data['expected_count']
            received_indices = doc_data['received_indices']
            
            missing_indices = MissingAnalyticsDetector.detect_missing_indices(
                expected_count, received_indices
            )
            
            if missing_indices:
                missing_analytics[doc_id] = missing_indices
        
        return missing_analytics

