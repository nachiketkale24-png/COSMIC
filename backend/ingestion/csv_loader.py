"""
CSV data loader for observed and model astronomical data.
Loads CSV files and returns standardized DataFrames.
"""

import pandas as pd
from typing import Dict, Any


def load_csv(file_path: str) -> pd.DataFrame:
    """
    Load CSV file containing astronomical observation or model data.
    
    Expected columns:
    - time (ISO format or MJD)
    - ra (right ascension in degrees)
    - dec (declination in degrees)
    - distance (optional, in AU or km)
    
    Args:
        file_path: Path to CSV file
        
    Returns:
        DataFrame with columns: time, ra, dec, distance (if present)
    """
    df = pd.read_csv(file_path)
    
    # Validate required columns
    required_cols = ['time', 'ra', 'dec']
    missing = [col for col in required_cols if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    
    return df


def validate_csv_structure(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Validate CSV structure and return metadata.
    
    Args:
        df: DataFrame to validate
        
    Returns:
        Dictionary with validation info: num_rows, columns, has_distance
    """
    metadata = {
        'num_rows': len(df),
        'columns': list(df.columns),
        'has_distance': 'distance' in df.columns,
        'time_range': (df['time'].min(), df['time'].max()) if not df.empty else (None, None)
    }
    
    return metadata
