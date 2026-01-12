"""
Unit standardization for astronomical data.
Ensures all coordinates and distances use consistent units.
"""

import pandas as pd
import astropy.units as u
from astropy.coordinates import Angle


def standardize_units(df: pd.DataFrame, unit_config: dict = None) -> pd.DataFrame:
    """
    Standardize units for astronomical coordinates and distances.
    
    Default assumptions:
    - RA/Dec are in degrees
    - Distance is in AU
    - Time is in ISO format or MJD
    
    Args:
        df: DataFrame with columns: time, ra, dec, distance (optional)
        unit_config: Optional dict specifying input units
                     Example: {'ra': 'hourangle', 'dec': 'deg', 'distance': 'km'}
        
    Returns:
        DataFrame with standardized units (RA/Dec in degrees, distance in AU)
    """
    df = df.copy()
    
    if unit_config is None:
        unit_config = {}
    
    # Standardize RA (convert to degrees if needed)
    ra_unit = unit_config.get('ra', 'deg')
    if ra_unit == 'hourangle':
        # Convert from hours to degrees
        df['ra'] = df['ra'] * 15.0
    elif ra_unit != 'deg':
        raise ValueError(f"Unsupported RA unit: {ra_unit}")
    
    # Ensure RA is in [0, 360)
    df['ra'] = df['ra'] % 360.0
    
    # DEC should be in degrees (already standard)
    # Ensure DEC is in [-90, 90]
    if (df['dec'] < -90).any() or (df['dec'] > 90).any():
        raise ValueError("Declination values out of valid range [-90, 90]")
    
    # Standardize distance to AU if present
    if 'distance' in df.columns:
        dist_unit = unit_config.get('distance', 'AU')
        if dist_unit == 'km':
            # Convert km to AU (1 AU = 149597870.7 km)
            df['distance'] = df['distance'] / 149597870.7
        elif dist_unit != 'AU':
            raise ValueError(f"Unsupported distance unit: {dist_unit}")
    
    return df


def add_unit_metadata(df: pd.DataFrame) -> dict:
    """
    Add metadata describing the units used in the DataFrame.
    
    Returns:
        Dictionary with unit information
    """
    metadata = {
        'ra_unit': 'degrees',
        'dec_unit': 'degrees',
        'distance_unit': 'AU' if 'distance' in df.columns else None,
        'time_format': 'ISO/MJD'
    }
    
    return metadata
