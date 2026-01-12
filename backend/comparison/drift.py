"""
Drift computation for tracking residuals over time.
Analyzes how model-observation differences evolve temporally.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, List


def compute_drift(residuals_df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute drift (residuals as function of time).
    
    Drift is simply the residuals sorted by time, but this function
    adds convenience columns and ensures proper ordering.
    
    Args:
        residuals_df: DataFrame with time_mjd and residual columns
        
    Returns:
        DataFrame sorted by time with drift-related columns
    """
    df = residuals_df.copy()
    
    # Sort by time
    df = df.sort_values('time_mjd').reset_index(drop=True)
    
    # Add time since first observation (in days)
    df['elapsed_days'] = df['time_mjd'] - df['time_mjd'].iloc[0]
    
    # Add sequential index
    df['observation_index'] = range(len(df))
    
    return df


def compute_drift_rate(drift_df: pd.DataFrame, 
                       residual_col: str = 'residual_angular_arcsec') -> Dict[str, Any]:
    """
    Compute rate of drift using linear regression.
    
    Args:
        drift_df: DataFrame from compute_drift
        residual_col: Name of residual column to analyze
        
    Returns:
        Dictionary with drift rate and fit quality metrics
    """
    if residual_col not in drift_df.columns:
        return {'error': f'Column {residual_col} not found'}
    
    # Simple linear fit: residual = slope * time + intercept
    time = drift_df['elapsed_days'].values
    residual = drift_df[residual_col].values
    
    # Use numpy polyfit for linear regression
    slope, intercept = np.polyfit(time, residual, 1)
    
    # Compute R-squared
    y_pred = slope * time + intercept
    ss_res = np.sum((residual - y_pred) ** 2)
    ss_tot = np.sum((residual - residual.mean()) ** 2)
    r_squared = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0
    
    return {
        'drift_rate': float(slope),
        'drift_rate_units': f'{residual_col.split("_")[1]}/day',
        'intercept': float(intercept),
        'r_squared': float(r_squared),
        'time_span_days': float(time[-1] - time[0]) if len(time) > 1 else 0
    }


def get_drift_summary(drift_df: pd.DataFrame) -> Dict[str, Any]:
    """
    Generate comprehensive drift summary.
    
    Args:
        drift_df: DataFrame from compute_drift
        
    Returns:
        Dictionary with drift metrics and time series data
    """
    summary = {
        'time_span_days': float(drift_df['elapsed_days'].max()),
        'num_observations': len(drift_df),
        'first_time_iso': drift_df['time_iso'].iloc[0] if 'time_iso' in drift_df.columns else None,
        'last_time_iso': drift_df['time_iso'].iloc[-1] if 'time_iso' in drift_df.columns else None
    }
    
    # Compute drift rates for available residual types
    if 'residual_angular_arcsec' in drift_df.columns:
        summary['angular_drift'] = compute_drift_rate(drift_df, 'residual_angular_arcsec')
    
    if 'residual_distance_au' in drift_df.columns:
        summary['distance_drift'] = compute_drift_rate(drift_df, 'residual_distance_au')
    
    return summary


def get_drift_timeseries(drift_df: pd.DataFrame) -> List[Dict[str, Any]]:
    """
    Extract time series data for plotting.
    
    Args:
        drift_df: DataFrame from compute_drift
        
    Returns:
        List of dictionaries, each containing time and residual values
    """
    timeseries = []
    
    for _, row in drift_df.iterrows():
        point = {
            'time_mjd': float(row['time_mjd']),
            'time_iso': row.get('time_iso', ''),
            'elapsed_days': float(row['elapsed_days'])
        }
        
        # Add available residuals
        if 'residual_angular_arcsec' in row:
            point['residual_angular_arcsec'] = float(row['residual_angular_arcsec'])
        
        if 'residual_distance_au' in row:
            point['residual_distance_au'] = float(row['residual_distance_au'])
        
        timeseries.append(point)
    
    return timeseries
