import React, { useState } from 'react';

/**
 * Component for setting up and running a comparison.
 */
export default function ComparisonSetup({ onComparisonComplete }) {
  const [observedFile, setObservedFile] = useState(null);
  const [modelFile, setModelFile] = useState(null);
  const [objectName, setObjectName] = useState('Voyager-1');
  const [obsTimeFormat, setObsTimeFormat] = useState('auto');
  const [modelTimeFormat, setModelTimeFormat] = useState('auto');
  const [toleranceDays, setToleranceDays] = useState(0.1);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  
  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!observedFile || !modelFile) {
      setError('Please select both files');
      return;
    }
    
    setIsLoading(true);
    setError(null);
    
    try {
      // Import API dynamically to avoid issues
      const { api } = await import('../services/api.js');
      
      const results = await api.compare(observedFile, modelFile, {
        objectName,
        obsTimeFormat: obsTimeFormat === 'auto' ? null : obsTimeFormat,
        modelTimeFormat: modelTimeFormat === 'auto' ? null : modelTimeFormat,
        toleranceDays: parseFloat(toleranceDays)
      });
      
      onComparisonComplete(results);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };
  
  return (
    <div style={styles.container}>
      <h2 style={styles.title}>Model-Observation Comparison</h2>
      
      <form onSubmit={handleSubmit} style={styles.form}>
        <div style={styles.formGroup}>
          <label style={styles.label}>Object Name</label>
          <input
            type="text"
            value={objectName}
            onChange={(e) => setObjectName(e.target.value)}
            style={styles.input}
            placeholder="e.g., Voyager-1"
          />
        </div>
        
        <div style={styles.formGroup}>
          <label style={styles.label}>Observed Data (CSV or FITS)</label>
          <input
            type="file"
            accept=".csv,.fits"
            onChange={(e) => setObservedFile(e.target.files[0])}
            style={styles.fileInput}
          />
          {observedFile && <span style={styles.filename}>{observedFile.name}</span>}
        </div>
        
        <div style={styles.formGroup}>
          <label style={styles.label}>Model Data (CSV)</label>
          <input
            type="file"
            accept=".csv"
            onChange={(e) => setModelFile(e.target.files[0])}
            style={styles.fileInput}
          />
          {modelFile && <span style={styles.filename}>{modelFile.name}</span>}
        </div>
        
        <div style={styles.formRow}>
          <div style={styles.formGroup}>
            <label style={styles.label}>Observed Time Format</label>
            <select
              value={obsTimeFormat}
              onChange={(e) => setObsTimeFormat(e.target.value)}
              style={styles.select}
            >
              <option value="auto">Auto-detect</option>
              <option value="iso">ISO</option>
              <option value="mjd">MJD</option>
              <option value="jd">JD</option>
            </select>
          </div>
          
          <div style={styles.formGroup}>
            <label style={styles.label}>Model Time Format</label>
            <select
              value={modelTimeFormat}
              onChange={(e) => setModelTimeFormat(e.target.value)}
              style={styles.select}
            >
              <option value="auto">Auto-detect</option>
              <option value="iso">ISO</option>
              <option value="mjd">MJD</option>
              <option value="jd">JD</option>
            </select>
          </div>
        </div>
        
        <div style={styles.formGroup}>
          <label style={styles.label}>Time Tolerance (days)</label>
          <input
            type="number"
            step="0.01"
            value={toleranceDays}
            onChange={(e) => setToleranceDays(e.target.value)}
            style={styles.input}
          />
        </div>
        
        {error && <div style={styles.error}>{error}</div>}
        
        <button
          type="submit"
          disabled={isLoading}
          style={{...styles.button, ...(isLoading ? styles.buttonDisabled : {})}}
        >
          {isLoading ? 'Processing...' : 'Run Comparison'}
        </button>
      </form>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: '600px',
    margin: '0 auto',
    padding: '20px'
  },
  title: {
    fontSize: '24px',
    fontWeight: 'bold',
    marginBottom: '20px',
    color: '#333'
  },
  form: {
    display: 'flex',
    flexDirection: 'column',
    gap: '15px'
  },
  formGroup: {
    display: 'flex',
    flexDirection: 'column',
    gap: '5px'
  },
  formRow: {
    display: 'grid',
    gridTemplateColumns: '1fr 1fr',
    gap: '15px'
  },
  label: {
    fontSize: '14px',
    fontWeight: '500',
    color: '#555'
  },
  input: {
    padding: '8px 12px',
    border: '1px solid #ccc',
    borderRadius: '4px',
    fontSize: '14px'
  },
  select: {
    padding: '8px 12px',
    border: '1px solid #ccc',
    borderRadius: '4px',
    fontSize: '14px',
    backgroundColor: 'white'
  },
  fileInput: {
    fontSize: '14px'
  },
  filename: {
    fontSize: '12px',
    color: '#666',
    fontStyle: 'italic'
  },
  button: {
    padding: '12px 24px',
    backgroundColor: '#007bff',
    color: 'white',
    border: 'none',
    borderRadius: '4px',
    fontSize: '16px',
    fontWeight: '500',
    cursor: 'pointer',
    marginTop: '10px'
  },
  buttonDisabled: {
    backgroundColor: '#ccc',
    cursor: 'not-allowed'
  },
  error: {
    padding: '10px',
    backgroundColor: '#fee',
    border: '1px solid #fcc',
    borderRadius: '4px',
    color: '#c00',
    fontSize: '14px'
  }
};
