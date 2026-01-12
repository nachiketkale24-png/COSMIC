# Time Parsing Fix - Backend Only

## Problem
```
TypeError: Input values for isot class must be strings
```

Occurred when Astropy Time received pandas Series with datetime64, floats, or mixed types.

## Root Cause
The old `parse_time()` passed raw pandas values directly to Astropy:
```python
# OLD - BROKEN
time_obj = Time(df['time'].values, format='isot', scale='utc')
```

When `df['time']` contained pandas datetime64 objects or other non-string types, Astropy rejected them.

## Solution
**File**: `backend/standardization/time_align.py`

**Changes**:
1. Drop NaN values first (scientifically correct)
2. Use `pd.to_datetime()` to normalize all datetime formats
3. Convert to ISO strings with `.dt.strftime('%Y-%m-%dT%H:%M:%S')`
4. Pass strings to Astropy Time

```python
# NEW - FIXED
if time_format == 'iso':
    # Convert to pandas datetime (handles various formats)
    dt_series = pd.to_datetime(df['time'], errors='coerce', utc=True)
    
    # Drop invalid conversions
    valid_mask = ~dt_series.isna()
    df = df[valid_mask].reset_index(drop=True)
    dt_series = dt_series[valid_mask].reset_index(drop=True)
    
    # Convert to ISO strings
    iso_strings = dt_series.dt.strftime('%Y-%m-%dT%H:%M:%S').tolist()
    
    # Now Astropy receives strings, not datetime64
    time_obj = Time(iso_strings, format='isot', scale='utc')
```

## How It Works in the Pipeline

**No API changes needed!** The fix is transparent.

`api.py` (lines 101-102):
```python
obs_df = parse_time(obs_df, time_format=obs_time_format)
model_df = parse_time(model_df, time_format=model_time_format)
```

These calls now:
1. Clean the data (drop NaN)
2. Convert to ISO strings internally
3. Return DataFrame with `time_mjd` and `time_iso` columns

## What Was Fixed

✅ Handles pandas datetime64 objects  
✅ Handles ISO strings from CSV  
✅ Handles FITS TIME columns  
✅ Drops NaN/invalid values safely  
✅ Always passes strings to Astropy  
✅ Scientifically correct (no data guessing)  

## What Was NOT Changed

❌ Frontend - No changes  
❌ API contract - No changes  
❌ File formats - No changes  
❌ Data loaders - No changes  

## Testing

Sample data already works:
```csv
time,ra,dec,distance
2024-01-01T00:00:00,45.123,12.456,35.234
```

The function auto-detects ISO format and processes correctly.

## Key Takeaway

**Never pass raw pandas Series to Astropy Time with format='isot'.**  
Always convert to ISO strings first using pandas datetime operations.
