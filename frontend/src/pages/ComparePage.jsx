import React, { useState } from 'react';
import ComparisonSetup from '../components/ComparisonSetup';
import DriftPlot from '../components/DriftPlot';
import SummaryCard from '../components/SummaryCard';

/**
 * Main comparison page.
 * Manages state for the three-screen flow.
 */
export default function ComparePage() {
  const [results, setResults] = useState(null);
  
  const handleComparisonComplete = (data) => {
    setResults(data);
  };
  
  const handleReset = () => {
    setResults(null);
  };
  
  return (
    <div style={styles.page}>
      <header style={styles.header}>
        <h1 style={styles.headerTitle}>Model-Observation Validation Engine</h1>
        <p style={styles.headerSubtitle}>
          Astronomical Data Comparison Tool
        </p>
      </header>
      
      <main style={styles.main}>
        {!results ? (
          <ComparisonSetup onComparisonComplete={handleComparisonComplete} />
        ) : (
          <div style={styles.results}>
            <button onClick={handleReset} style={styles.resetButton}>
              ← New Comparison
            </button>
            
            <div style={styles.resultSection}>
              <SummaryCard 
                summary={results.summary} 
                metadata={results.metadata} 
              />
            </div>
            
            <div style={styles.resultSection}>
              <DriftPlot timeseries={results.timeseries} />
            </div>
          </div>
        )}
      </main>
      
      <footer style={styles.footer}>
        <p style={styles.footerText}>
          Model-Observation Validation Engine v1.0 | Hackathon Prototype
        </p>
      </footer>
    </div>
  );
}

const styles = {
  page: {
    minHeight: '100vh',
    display: 'flex',
    flexDirection: 'column',
    backgroundColor: '#f5f5f5'
  },
  header: {
    backgroundColor: '#007bff',
    color: 'white',
    padding: '30px 20px',
    textAlign: 'center',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
  },
  headerTitle: {
    margin: '0',
    fontSize: '32px',
    fontWeight: 'bold'
  },
  headerSubtitle: {
    margin: '10px 0 0 0',
    fontSize: '16px',
    opacity: '0.9'
  },
  main: {
    flex: 1,
    padding: '40px 20px',
    maxWidth: '1200px',
    width: '100%',
    margin: '0 auto'
  },
  results: {
    display: 'flex',
    flexDirection: 'column',
    gap: '20px'
  },
  resetButton: {
    padding: '10px 20px',
    backgroundColor: '#6c757d',
    color: 'white',
    border: 'none',
    borderRadius: '4px',
    fontSize: '14px',
    cursor: 'pointer',
    alignSelf: 'flex-start'
  },
  resultSection: {
    marginBottom: '20px'
  },
  footer: {
    backgroundColor: '#333',
    color: 'white',
    padding: '20px',
    textAlign: 'center'
  },
  footerText: {
    margin: '0',
    fontSize: '14px',
    opacity: '0.8'
  }
};
