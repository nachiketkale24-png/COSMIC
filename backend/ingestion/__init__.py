"""Ingestion module for loading astronomical data from various formats."""

from .csv_loader import load_csv, validate_csv_structure
from .fits_loader import load_fits, get_fits_metadata

__all__ = ['load_csv', 'validate_csv_structure', 'load_fits', 'get_fits_metadata']
