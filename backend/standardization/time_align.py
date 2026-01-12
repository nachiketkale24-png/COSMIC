"""
Time alignment for astronomical data.
Handles time format conversion and temporal matching between datasets.
"""

import pandas as pd
import numpy as np
from astropy.time import Time


def parse_time(df: pd.DataFrame, time_format: str = None) -> pd.DataFrame:
    """
    Parse time column and convert to standard format.
    
    IMPORTANT: This function always converts to ISO strings before passing to Astropy.
    This prevents TypeError when Astropy receives non-string types.
    
    Supports:
    - ISO format strings (e.g., '2024-01-01T12:00:00')
    - Modified Julian Date (MJD)
    - Julian Date (JD)
    - Pandas datetime64 objects
    
    Args:
        df: DataFrame with 'time' column
        time_format: Format hint ('iso', 'mjd', 'jd', or None for auto-detect)
        
    Returns:
        DataFrame with added 'time_mjd' and 'time_iso' columns
    """
    df = df.copy()
    
    # Drop rows with NaN/null time values (scientifically correct - no guessing)
    df = df.dropna(subset=['time']).reset_index(drop=True)
    
    if len(df) == 0:
        raise ValueError("No valid time values found after dropping NaN")
    
    # Auto-detect format if not specified
    if time_format is None:
        sample = df['time'].iloc[0]
        if isinstance(sample, str):
            time_format = 'iso'
        elif isinstance(sample, (np.datetime64, pd.Timestamp)):
            time_format = 'iso'  # Will be converted via pd.to_datetime
        elif 50000 < float(sample) < 70000:  # MJD range
            time_format = 'mjd'
        elif 2450000 < float(sample) < 2470000:  # JD range
            time_format = 'jd'
        else:
            raise ValueError("Unable to auto-detect time format")
    
    # Convert to ISO strings (required for Astropy Time with format='isot')
    if time_format == 'iso':
        # Use pandas to handle various datetime formats, then convert to ISO strings
        dt_series = pd.to_datetime(df['time'], errors='coerce', utc=True)
        # Drop any rows that failed conversion
        valid_mask = ~dt_series.isna()
        df = df[valid_mask].reset_index(drop=True)
        dt_series = dt_series[valid_mask].reset_index(drop=True)
        
        if len(df) == 0:
            raise ValueError("No valid ISO time values after conversion")
        
        # Convert to ISO strings: YYYY-MM-DDTHH:MM:SS
        iso_strings = dt_series.dt.strftime('%Y-%m-%dT%H:%M:%S').tolist()
        time_obj = Time(iso_strings, format='isot', scale='utc')
    
    elif time_format == 'mjd':
        # MJD values - numeric, pass directly to Astropy
        time_obj = Time(df['time'].values, format='mjd', scale='utc')
    
    elif time_format == 'jd':
        # JD values - numeric, pass directly to Astropy
        time_obj = Time(df['time'].values, format='jd', scale='utc')
    
    else:
        raise ValueError(f"Unsupported time format: {time_format}")
    
    # Add standardized MJD column
    df['time_mjd'] = time_obj.mjd
    
    # Add ISO string for readability
    df['time_iso'] = time_obj.isot
    
    return df


def align_datasets(obs_df: pd.DataFrame, model_df: pd.DataFrame, 
                   tolerance_days: float = 0.1) -> pd.DataFrame:
    """
    Align observed and model datasets by matching timestamps.
    
    For each observation time, find the closest model time within tolerance.
    
    Args:
        obs_df: Observed data with 'time_mjd' column
        model_df: Model data with 'time_mjd' column
        tolerance_days: Maximum time difference for matching (days)
        
    Returns:
        DataFrame with aligned rows containing both obs and model data
    """
    aligned_rows = []
    
    for idx, obs_row in obs_df.iterrows():
        obs_time = obs_row['time_mjd']
        
        # Find closest model time
        time_diffs = np.abs(model_df['time_mjd'].values - obs_time)
        min_diff_idx = np.argmin(time_diffs)
        min_diff = time_diffs[min_diff_idx]
        
        # Check if within tolerance
        if min_diff <= tolerance_days:
            model_row = model_df.iloc[min_diff_idx]
            
            # Combine data
            aligned = {
                'time_mjd': obs_time,
                'time_iso': obs_row.get('time_iso', ''),
                'obs_ra': obs_row['ra'],
                'obs_dec': obs_row['dec'],
                'model_ra': model_row['ra'],
                'model_dec': model_row['dec'],
                'time_diff_days': min_diff
            }
            
            # Include distance if present
            if 'distance' in obs_row:
                aligned['obs_distance'] = obs_row['distance']
            if 'distance' in model_row:
                aligned['model_distance'] = model_row['distance']
            
            # Include Cartesian if present
            for coord in ['x', 'y', 'z']:
                if coord in obs_row:
                    aligned[f'obs_{coord}'] = obs_row[coord]
                if coord in model_row:
                    aligned[f'model_{coord}'] = model_row[coord]
            
            aligned_rows.append(aligned)
    
    return pd.DataFrame(aligned_rows)
