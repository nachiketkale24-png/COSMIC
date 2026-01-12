"""Comparison module for computing residuals and drift."""

from .residuals import compute_residuals, compute_residual_statistics, identify_outliers
from .drift import compute_drift, compute_drift_rate, get_drift_summary, get_drift_timeseries

__all__ = [
    'compute_residuals', 'compute_residual_statistics', 'identify_outliers',
    'compute_drift', 'compute_drift_rate', 'get_drift_summary', 'get_drift_timeseries'
]
