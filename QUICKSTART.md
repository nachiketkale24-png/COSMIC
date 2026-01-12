# Quick Start Guide

## Automated Setup (Recommended)

Run the setup script:
```powershell
.\setup.ps1
```

This will:
1. Check Python and Node.js installations
2. Create Python virtual environment
3. Install all dependencies for backend and frontend

## Manual Setup

### Backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Frontend

```powershell
cd frontend
npm install
```

## Running the Application

### Terminal 1 - Backend

```powershell
cd backend
.\venv\Scripts\Activate.ps1
python main.py
```

Backend will be available at http://localhost:8000

### Terminal 2 - Frontend

```powershell
cd frontend
npm run dev
```

Frontend will be available at http://localhost:3000

## Testing with Sample Data

1. Open http://localhost:3000
2. Use the sample files:
   - Observed: `sample_data/observed_voyager1.csv`
   - Model: `sample_data/model_voyager1.csv`
3. Set object name: "Voyager-1"
4. Click "Run Comparison"

You should see:
- A drift plot showing residuals over 10 days
- Summary statistics with drift rate and R² values

## Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed: `python --version`
- Check all dependencies installed: `pip list`
- Look for errors in terminal output

### Frontend won't start
- Ensure Node.js 16+ is installed: `node --version`
- Delete `node_modules` and run `npm install` again
- Check for port conflicts (default: 3000)

### CORS errors
- Ensure backend is running on port 8000
- Check browser console for specific errors
- Verify API_BASE_URL in `frontend/src/services/api.js`

### File upload fails
- Check file format (CSV or FITS)
- Verify required columns: time, ra, dec
- Check backend logs for detailed error messages

## System Requirements

- Python 3.8 or higher
- Node.js 16 or higher
- 2GB RAM minimum
- Modern web browser (Chrome, Firefox, Edge)

## API Testing (Optional)

Test the backend API directly:

```powershell
# Health check
curl http://localhost:8000/

# Upload files (using curl or Postman)
curl -X POST http://localhost:8000/compare `
  -F "observed_file=@sample_data/observed_voyager1.csv" `
  -F "model_file=@sample_data/model_voyager1.csv" `
  -F "object_name=Voyager-1"
```

## Next Steps

1. Try with your own data files
2. Experiment with different time tolerances
3. Compare different astronomical objects
4. Analyze the drift patterns

## Getting Help

Check the README files:
- Main: `README.md`
- Backend: `backend/README.md`
- Frontend: `frontend/README.md`
- Sample Data: `sample_data/README.md`
