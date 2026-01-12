"""
FastAPI endpoints for Model-Observation Validation Engine.
Provides API for uploading data and running comparisons.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
import tempfile
import os
from pathlib import Path

from ingestion import load_csv, load_fits
from standardization import standardize_units, parse_time, add_cartesian_coords, align_datasets
from comparison import compute_residuals, compute_residual_statistics, compute_drift, get_drift_summary, get_drift_timeseries
from storage import ResultsStore


app = FastAPI(title="Model-Observation Validation Engine")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize results storage
results_store = ResultsStore(storage_path="results", use_sqlite=False)


@app.get("/")
def read_root():
    """Health check endpoint."""
    return {
        "service": "Model-Observation Validation Engine",
        "status": "operational",
        "version": "1.0.0"
    }


@app.post("/compare")
async def compare_datasets(
    observed_file: UploadFile = File(...),
    model_file: UploadFile = File(...),
    object_name: Optional[str] = Form("Unknown"),
    obs_time_format: Optional[str] = Form(None),
    model_time_format: Optional[str] = Form(None),
    tolerance_days: Optional[float] = Form(0.1)
):
    """
    Compare observed and model datasets.
    
    Args:
        observed_file: CSV or FITS file with observed data
        model_file: CSV file with model data
        object_name: Name of astronomical object
        obs_time_format: Time format for observed data ('iso', 'mjd', 'jd', or None)
        model_time_format: Time format for model data
        tolerance_days: Maximum time difference for matching (days)
        
    Returns:
        JSON with drift metrics and time series data
    """
    try:
        # Save uploaded files temporarily
        with tempfile.TemporaryDirectory() as tmpdir:
            obs_path = Path(tmpdir) / observed_file.filename
            model_path = Path(tmpdir) / model_file.filename
            
            # Write files
            with open(obs_path, 'wb') as f:
                f.write(await observed_file.read())
            
            with open(model_path, 'wb') as f:
                f.write(await model_file.read())
            
            # Load observed data
            if observed_file.filename.endswith('.fits'):
                obs_df = load_fits(str(obs_path))
            elif observed_file.filename.endswith('.csv'):
                obs_df = load_csv(str(obs_path))
            else:
                raise HTTPException(status_code=400, 
                                  detail="Observed file must be CSV or FITS")
            
            # Load model data (always CSV)
            if not model_file.filename.endswith('.csv'):
                raise HTTPException(status_code=400, 
                                  detail="Model file must be CSV")
            model_df = load_csv(str(model_path))
            
            # Standardize units
            obs_df = standardize_units(obs_df)
            model_df = standardize_units(model_df)
            
            # Parse time
            obs_df = parse_time(obs_df, time_format=obs_time_format)
            model_df = parse_time(model_df, time_format=model_time_format)
            
            # Add Cartesian coordinates if distance is available
            if 'distance' in obs_df.columns:
                obs_df = add_cartesian_coords(obs_df)
            if 'distance' in model_df.columns:
                model_df = add_cartesian_coords(model_df)
            
            # Align datasets by time
            aligned_df = align_datasets(obs_df, model_df, tolerance_days=tolerance_days)
            
            if aligned_df.empty:
                raise HTTPException(status_code=400, 
                                  detail="No matching time points found within tolerance")
            
            # Compute residuals
            residuals_df = compute_residuals(aligned_df)
            
            # Compute drift
            drift_df = compute_drift(residuals_df)
            
            # Get summary statistics
            residual_stats = compute_residual_statistics(residuals_df)
            drift_summary = get_drift_summary(drift_df)
            drift_timeseries = get_drift_timeseries(drift_df)
            
            # Combine results
            results = {
                'summary': {
                    **drift_summary,
                    'residual_stats': residual_stats
                },
                'timeseries': drift_timeseries,
                'metadata': {
                    'object_name': object_name,
                    'observed_file': observed_file.filename,
                    'model_file': model_file.filename,
                    'tolerance_days': tolerance_days
                }
            }
            
            # Store results
            result_id = results_store.save_results(results, object_name)
            results['result_id'] = result_id
            
            return results
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/results/{result_id}")
def get_results(result_id: str):
    """
    Retrieve stored comparison results.
    
    Args:
        result_id: Identifier of stored results
        
    Returns:
        JSON with stored results or 404 if not found
    """
    results = results_store.load_results(result_id)
    
    if results is None:
        raise HTTPException(status_code=404, detail="Results not found")
    
    return results
