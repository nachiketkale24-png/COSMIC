# Model-Observation Validation Engine

A minimal hackathon prototype for comparing observed astronomical data against model predictions.

## System Overview

This system compares two datasets:
- **Observed Data**: Real astronomical observations (CSV or FITS)
- **Model Data**: Theoretical predictions (CSV)

It computes:
- Residuals (position differences)
- Drift over time
- Summary statistics

## Project Structure

```
project-root/
├── backend/              # Python FastAPI backend
│   ├── ingestion/        # Data loaders (CSV, FITS)
│   ├── standardization/  # Unit/time/coordinate standardization
│   ├── comparison/       # Residual and drift computation
│   ├── storage/          # Results storage
│   ├── api.py            # FastAPI endpoints
│   ├── main.py           # Entry point
│   └── requirements.txt
│
├── frontend/             # React frontend
│   ├── src/
│   │   ├── components/   # UI components
│   │   ├── pages/        # Main page
│   │   └── services/     # API client
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## Quick Start

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
python main.py
```

Backend runs at http://localhost:8000

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at http://localhost:3000

## Usage

1. Open http://localhost:3000
2. Upload observed data (CSV or FITS file)
3. Upload model data (CSV file)
4. Configure comparison parameters
5. Click "Run Comparison"
6. View drift plot and summary statistics

## Data Format

### CSV Format
```csv
time,ra,dec,distance
2024-01-01T00:00:00,45.5,12.3,5.2
2024-01-02T00:00:00,45.6,12.4,5.3
```

Required columns:
- `time`: ISO format, MJD, or JD
- `ra`: Right ascension (degrees)
- `dec`: Declination (degrees)
- `distance`: Optional (AU)

### FITS Format
Binary table with columns: TIME, RA, DEC, DISTANCE (optional)

## API Endpoints

### POST /compare
Upload and compare datasets.

**Parameters:**
- `observed_file`: File upload
- `model_file`: File upload
- `object_name`: String (optional)
- `obs_time_format`: String (optional: 'iso', 'mjd', 'jd')
- `model_time_format`: String (optional)
- `tolerance_days`: Float (default: 0.1)

**Response:**
```json
{
  "summary": {
    "num_observations": 50,
    "time_span_days": 365.0,
    "angular_drift": {
      "drift_rate": 0.5,
      "drift_rate_units": "arcsec/day",
      "r_squared": 0.95
    },
    "residual_stats": {...}
  },
  "timeseries": [...],
  "metadata": {...}
}
```

### GET /results/{result_id}
Retrieve stored comparison results.

## Tech Stack

**Backend:**
- Python 3.8+
- FastAPI
- Pandas
- Astropy
- NumPy

**Frontend:**
- React 18
- Vite
- Chart.js
- Fetch API

## Features

✓ CSV and FITS file support  
✓ Automatic time format detection  
✓ Unit standardization (RA/Dec in degrees, distance in AU)  
✓ Coordinate system handling (ICRS)  
✓ Temporal alignment with configurable tolerance  
✓ Residual computation (angular and 3D distance)  
✓ Drift rate calculation with linear regression  
✓ Interactive time series visualization  
✓ Summary statistics (mean, max, R²)  
✓ JSON-based results storage  

## Limitations (By Design)

- Single object comparison only
- No authentication
- No dashboard/multi-view
- No VO federation
- No advanced analytics
- Minimal error handling
- No database (JSON storage)

## Example: Voyager-1 Comparison

The system is designed to handle cases like:
- Observed: JPL Horizons ephemeris data
- Model: Simplified trajectory model
- Output: Drift curve showing model deviation over time

## Development Notes

This is a **hackathon prototype** focused on:
- Correctness over optimization
- Readability over efficiency
- Minimal viable features only

Not production-ready. Use for demonstration and validation purposes only.

## License

Hackathon prototype - educational use only.
