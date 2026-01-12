# Model-Observation Validation Engine - Backend

## Setup

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the server:
```bash
python main.py
```

Server will be available at http://localhost:8000

## API Endpoints

### POST /compare
Upload observed and model datasets to compute drift.

**Parameters:**
- `observed_file`: CSV or FITS file with observed data
- `model_file`: CSV file with model data
- `object_name`: Name of astronomical object (optional)
- `obs_time_format`: Time format for observed data (optional: 'iso', 'mjd', 'jd')
- `model_time_format`: Time format for model data (optional)
- `tolerance_days`: Maximum time difference for matching in days (default: 0.1)

**Response:**
```json
{
  "summary": {
    "time_span_days": 365.0,
    "num_observations": 50,
    "angular_drift": {
      "drift_rate": 0.5,
      "drift_rate_units": "arcsec/day",
      "r_squared": 0.95
    }
  },
  "timeseries": [...],
  "metadata": {...}
}
```

### GET /results/{result_id}
Retrieve stored comparison results.

## Data Format

### CSV Format
Required columns:
- `time`: ISO format or MJD
- `ra`: Right ascension (degrees)
- `dec`: Declination (degrees)
- `distance`: Optional, in AU

### FITS Format
Binary table with columns (case-insensitive):
- TIME or time
- RA or ra
- DEC or dec
- DISTANCE or distance (optional)
