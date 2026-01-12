"""
Residual computation for model-observation comparison.
Computes position differences between observed and modeled data.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any


def compute_residuals(aligned_df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute residuals between observed and model positions.
    
    Residuals are computed as:
    - Angular separation (for RA/Dec only data)
    - Euclidean distance (for data with x,y,z coordinates)
    
    Args:
        aligned_df: DataFrame from time_align.align_datasets with columns:
                   obs_ra, obs_dec, model_ra, model_dec
                   optionally: obs_x, obs_y, obs_z, model_x, model_y, model_z
        
    Returns:
        DataFrame with added residual columns
    """
    df = aligned_df.copy()
    
    # Compute angular separation (always available)
    from ..standardization.coordinates import angular_separation
    
    df['residual_angular_arcsec'] = angular_separation(
        df['obs_ra'].values,
        df['obs_dec'].values,
        df['model_ra'].values,
        df['model_dec'].values
    )
    
    # Compute 3D Euclidean distance if Cartesian coords available
    if all(col in df.columns for col in ['obs_x', 'obs_y', 'obs_z', 
                                          'model_x', 'model_y', 'model_z']):
        dx = df['obs_x'] - df['model_x']
        dy = df['obs_y'] - df['model_y']
        dz = df['obs_z'] - df['model_z']
        
        df['residual_distance_au'] = np.sqrt(dx**2 + dy**2 + dz**2)
        
        # Also compute components
        df['residual_dx_au'] = dx
        df['residual_dy_au'] = dy
        df['residual_dz_au'] = dz
    
    return df


def compute_residual_statistics(residuals_df: pd.DataFrame) -> Dict[str, Any]:
    """
    Compute summary statistics for residuals.
    
    Args:
        residuals_df: DataFrame with residual columns
        
    Returns:
        Dictionary with statistical measures
    """
    stats = {}
    
    # Angular residual stats
    if 'residual_angular_arcsec' in residuals_df.columns:
        angular = residuals_df['residual_angular_arcsec']
        stats['angular'] = {
            'mean_arcsec': float(angular.mean()),
            'std_arcsec': float(angular.std()),
            'min_arcsec': float(angular.min()),
            'max_arcsec': float(angular.max()),
            'median_arcsec': float(angular.median())
        }
    
    # Distance residual stats
    if 'residual_distance_au' in residuals_df.columns:
        distance = residuals_df['residual_distance_au']
        stats['distance'] = {
            'mean_au': float(distance.mean()),
            'std_au': float(distance.std()),
            'min_au': float(distance.min()),
            'max_au': float(distance.max()),
            'median_au': float(distance.median())
        }
    
    stats['num_points'] = len(residuals_df)
    
    return stats


def identify_outliers(residuals_df: pd.DataFrame, sigma: float = 3.0) -> pd.DataFrame:
    """
    Identify outlier points based on residuals.
    
    Args:
        residuals_df: DataFrame with residual columns
        sigma: Number of standard deviations for outlier threshold
        
    Returns:
        DataFrame with added 'is_outlier' boolean column
    """
    df = residuals_df.copy()
    
    # Use angular residuals for outlier detection
    if 'residual_angular_arcsec' in df.columns:
        residual_col = 'residual_angular_arcsec'
    elif 'residual_distance_au' in df.columns:
        residual_col = 'residual_distance_au'
    else:
        raise ValueError("No residual column found")
    
    mean = df[residual_col].mean()
    std = df[residual_col].std()
    threshold = mean + sigma * std
    
    df['is_outlier'] = df[residual_col] > threshold
    
    return df
