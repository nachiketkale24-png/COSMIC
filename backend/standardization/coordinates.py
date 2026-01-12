"""
Coordinate standardization for astronomical data.
Uses Astropy SkyCoord for coordinate transformations.
"""

import pandas as pd
import numpy as np
from astropy.coordinates import SkyCoord
import astropy.units as u


def create_skycoord(df: pd.DataFrame) -> SkyCoord:
    """
    Create Astropy SkyCoord objects from RA/Dec columns.
    
    Args:
        df: DataFrame with ra, dec columns (in degrees)
        
    Returns:
        SkyCoord object array
    """
    # Handle distance if present
    if 'distance' in df.columns:
        coords = SkyCoord(
            ra=df['ra'].values * u.degree,
            dec=df['dec'].values * u.degree,
            distance=df['distance'].values * u.AU,
            frame='icrs'
        )
    else:
        coords = SkyCoord(
            ra=df['ra'].values * u.degree,
            dec=df['dec'].values * u.degree,
            frame='icrs'
        )
    
    return coords


def add_cartesian_coords(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add Cartesian (x, y, z) coordinates to DataFrame.
    Useful for computing Euclidean distances.
    
    Args:
        df: DataFrame with ra, dec, distance columns
        
    Returns:
        DataFrame with added x, y, z columns (in AU)
    """
    if 'distance' not in df.columns:
        raise ValueError("Distance column required for Cartesian conversion")
    
    df = df.copy()
    coords = create_skycoord(df)
    
    # Get Cartesian representation
    cart = coords.cartesian
    df['x'] = cart.x.to(u.AU).value
    df['y'] = cart.y.to(u.AU).value
    df['z'] = cart.z.to(u.AU).value
    
    return df


def angular_separation(ra1: np.ndarray, dec1: np.ndarray, 
                       ra2: np.ndarray, dec2: np.ndarray) -> np.ndarray:
    """
    Compute angular separation between two sets of coordinates.
    
    Args:
        ra1, dec1: First set of coordinates (degrees)
        ra2, dec2: Second set of coordinates (degrees)
        
    Returns:
        Angular separation in arcseconds
    """
    coord1 = SkyCoord(ra=ra1 * u.degree, dec=dec1 * u.degree, frame='icrs')
    coord2 = SkyCoord(ra=ra2 * u.degree, dec=dec2 * u.degree, frame='icrs')
    
    separation = coord1.separation(coord2)
    return separation.to(u.arcsec).value
