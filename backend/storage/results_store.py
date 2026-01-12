"""
Results storage for comparison outputs.
Stores drift analysis results as JSON or SQLite.
"""

import json
import pandas as pd
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime
import sqlite3


class ResultsStore:
    """
    Simple storage for comparison results.
    Supports both JSON file storage and SQLite database.
    """
    
    def __init__(self, storage_path: str = "results", use_sqlite: bool = False):
        """
        Initialize results storage.
        
        Args:
            storage_path: Directory for JSON files or path to SQLite database
            use_sqlite: If True, use SQLite; otherwise use JSON files
        """
        self.storage_path = Path(storage_path)
        self.use_sqlite = use_sqlite
        
        if use_sqlite:
            self.db_path = self.storage_path.with_suffix('.db')
            self._init_database()
        else:
            self.storage_path.mkdir(parents=True, exist_ok=True)
    
    def _init_database(self):
        """Initialize SQLite database schema."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS comparisons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                object_name TEXT,
                num_points INTEGER,
                mean_drift REAL,
                max_drift REAL,
                results_json TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_results(self, results: Dict[str, Any], object_name: str = "Unknown") -> str:
        """
        Save comparison results.
        
        Args:
            results: Dictionary containing drift summary and timeseries
            object_name: Name of astronomical object
            
        Returns:
            Identifier for stored results (timestamp or database ID)
        """
        timestamp = datetime.utcnow().isoformat()
        
        if self.use_sqlite:
            return self._save_to_sqlite(results, object_name, timestamp)
        else:
            return self._save_to_json(results, object_name, timestamp)
    
    def _save_to_json(self, results: Dict[str, Any], 
                      object_name: str, timestamp: str) -> str:
        """Save results to JSON file."""
        filename = f"{object_name}_{timestamp.replace(':', '-')}.json"
        filepath = self.storage_path / filename
        
        # Add metadata
        output = {
            'timestamp': timestamp,
            'object_name': object_name,
            'results': results
        }
        
        with open(filepath, 'w') as f:
            json.dump(output, f, indent=2)
        
        return timestamp
    
    def _save_to_sqlite(self, results: Dict[str, Any], 
                        object_name: str, timestamp: str) -> str:
        """Save results to SQLite database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Extract summary metrics
        summary = results.get('summary', {})
        num_points = summary.get('num_observations', 0)
        
        # Try to get mean drift from angular or distance
        angular_drift = summary.get('angular_drift', {})
        distance_drift = summary.get('distance_drift', {})
        mean_drift = angular_drift.get('intercept', distance_drift.get('intercept', 0))
        
        # Get max from timeseries
        timeseries = results.get('timeseries', [])
        max_drift = 0
        if timeseries:
            residuals = [p.get('residual_angular_arcsec', p.get('residual_distance_au', 0)) 
                        for p in timeseries]
            max_drift = max(residuals) if residuals else 0
        
        cursor.execute('''
            INSERT INTO comparisons 
            (timestamp, object_name, num_points, mean_drift, max_drift, results_json)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (timestamp, object_name, num_points, mean_drift, max_drift, 
              json.dumps(results)))
        
        conn.commit()
        result_id = cursor.lastrowid
        conn.close()
        
        return str(result_id)
    
    def load_results(self, identifier: str) -> Optional[Dict[str, Any]]:
        """
        Load stored results by identifier.
        
        Args:
            identifier: Timestamp (for JSON) or ID (for SQLite)
            
        Returns:
            Dictionary with results or None if not found
        """
        if self.use_sqlite:
            return self._load_from_sqlite(identifier)
        else:
            return self._load_from_json(identifier)
    
    def _load_from_json(self, timestamp: str) -> Optional[Dict[str, Any]]:
        """Load results from JSON file."""
        # Find file with matching timestamp
        for filepath in self.storage_path.glob("*.json"):
            with open(filepath, 'r') as f:
                data = json.load(f)
                if data.get('timestamp') == timestamp:
                    return data
        return None
    
    def _load_from_sqlite(self, result_id: str) -> Optional[Dict[str, Any]]:
        """Load results from SQLite database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT timestamp, object_name, results_json 
            FROM comparisons 
            WHERE id = ?
        ''', (result_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'timestamp': row[0],
                'object_name': row[1],
                'results': json.loads(row[2])
            }
        return None
