# Sample Data Files

This directory contains example data files for testing the Model-Observation Validation Engine.

## Files

### observed_voyager1.csv
Simulated observed positions for Voyager-1 spacecraft.
- Format: CSV
- Columns: time (ISO), ra (deg), dec (deg), distance (AU)
- Time span: 10 days
- Sampling: Daily

### model_voyager1.csv
Simulated model predictions for Voyager-1.
- Format: CSV
- Same structure as observed data
- Slight differences to demonstrate drift calculation

## Usage

1. Start the backend and frontend servers
2. Open the web interface
3. Upload `observed_voyager1.csv` as observed data
4. Upload `model_voyager1.csv` as model data
5. Set object name to "Voyager-1"
6. Click "Run Comparison"

Expected results:
- Small angular residuals (~0.1-0.2 arcsec)
- Small distance residuals (~0.001-0.004 AU)
- Positive drift rate showing gradual divergence

## Creating Your Own Data

### CSV Format Requirements
```csv
time,ra,dec,distance
2024-01-01T00:00:00,45.123,12.456,35.234
```

- `time`: ISO 8601 format, or MJD, or JD
- `ra`: Right ascension in degrees (0-360)
- `dec`: Declination in degrees (-90 to 90)
- `distance`: Optional, in AU

### FITS Format
Create a binary table FITS file with columns:
- TIME (ISO string, MJD, or JD)
- RA (degrees)
- DEC (degrees)
- DISTANCE (AU, optional)

You can create FITS files using Astropy:
```python
from astropy.table import Table
import astropy.units as u

t = Table([times, ras, decs, distances], 
          names=['TIME', 'RA', 'DEC', 'DISTANCE'])
t.write('my_data.fits', format='fits')
```
