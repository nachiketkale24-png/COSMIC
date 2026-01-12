# Model-Observation Validation Engine - Frontend

## Setup

1. Install dependencies:
```bash
npm install
```

2. Start development server:
```bash
npm run dev
```

The application will open at http://localhost:3000

## Build for Production

```bash
npm run build
```

## Features

### 1. Comparison Setup
- Upload observed data (CSV or FITS)
- Upload model data (CSV)
- Configure time formats and matching tolerance
- Submit for comparison

### 2. Drift Plot
- Interactive time series visualization
- Shows residuals over time
- Uses Chart.js for rendering

### 3. Summary Card
- Displays key metrics:
  - Number of observations
  - Time span
  - Drift rate
  - Mean and max residuals
  - R² fit quality

## Data Format Requirements

### CSV Files
Required columns:
- `time`: ISO format or MJD
- `ra`: Right ascension (degrees)
- `dec`: Declination (degrees)
- `distance`: Optional, in AU

### FITS Files
Binary table with columns:
- TIME or time
- RA or ra
- DEC or dec
- DISTANCE or distance (optional)
