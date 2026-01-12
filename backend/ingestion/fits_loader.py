"""
FITS data loader for observed astronomical data.
Uses Astropy to read FITS tables and convert to DataFrame.
"""

import pandas as pd
from astropy.io import fits
from astropy.table import Table
from typing import Dict, Any


def load_fits(file_path: str, extension: int = 1) -> pd.DataFrame:
    """
    Load FITS file containing astronomical observation data.
    
    Expected columns (case-insensitive):
    - time/TIME (ISO format or MJD)
    - ra/RA (right ascension in degrees)
    - dec/DEC (declination in degrees)
    - distance/DISTANCE (optional, in AU or km)
    
    Args:
        file_path: Path to FITS file
        extension: HDU extension number (default: 1 for binary table)
        
    Returns:
        DataFrame with standardized column names: time, ra, dec, distance
    """
    with fits.open(file_path) as hdul:
        # Read table from specified extension
        table = Table.read(hdul[extension])
    
    # Convert to pandas DataFrame
    df = table.to_pandas()
    
    # Normalize column names to lowercase
    df.columns = [col.lower() for col in df.columns]
    
    # Validate required columns
    required_cols = ['time', 'ra', 'dec']
    missing = [col for col in required_cols if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    
    return df


def get_fits_metadata(file_path: str, extension: int = 1) -> Dict[str, Any]:
    """
    Extract metadata from FITS file header.
    
    Args:
        file_path: Path to FITS file
        extension: HDU extension number
        
    Returns:
        Dictionary with FITS header metadata
    """
    with fits.open(file_path) as hdul:
        header = hdul[extension].header
        
        metadata = {
            'num_extensions': len(hdul),
            'nrows': header.get('NAXIS2', 0),
            'columns': header.get('TFIELDS', 0),
            'object': header.get('OBJECT', 'Unknown'),
            'date_obs': header.get('DATE-OBS', 'Unknown')
        }
    
    return metadata
