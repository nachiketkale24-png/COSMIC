import React from 'react';

/**
 * Component for displaying summary statistics.
 */
export default function SummaryCard({ summary, metadata }) {
  if (!summary) {
    return null;
  }
  
  const angularDrift = summary.angular_drift || {};
  const distanceDrift = summary.distance_drift || {};
  const residualStats = summary.residual_stats || {};
  
  return (
    <div style={styles.container}>
      <h3 style={styles.title}>Comparison Summary</h3>
      
      {metadata && (
        <div style={styles.section}>
          <h4 style={styles.sectionTitle}>Object Information</h4>
          <div style={styles.grid}>
            <StatItem label="Object" value={metadata.object_name} />
            <StatItem label="Observed File" value={metadata.observed_file} />
            <StatItem label="Model File" value={metadata.model_file} />
            <StatItem label="Tolerance" value={`${metadata.tolerance_days} days`} />
          </div>
        </div>
      )}
      
      <div style={styles.section}>
        <h4 style={styles.sectionTitle}>Time Coverage</h4>
        <div style={styles.grid}>
          <StatItem label="Observations" value={summary.num_observations} />
          <StatItem label="Time Span" value={`${summary.time_span_days?.toFixed(2)} days`} />
          <StatItem label="First Time" value={summary.first_time_iso} />
          <StatItem label="Last Time" value={summary.last_time_iso} />
        </div>
      </div>
      
      {angularDrift.drift_rate !== undefined && (
        <div style={styles.section}>
          <h4 style={styles.sectionTitle}>Angular Drift</h4>
          <div style={styles.grid}>
            <StatItem 
              label="Drift Rate" 
              value={`${angularDrift.drift_rate?.toFixed(4)} ${angularDrift.drift_rate_units}`}
              highlight={true}
            />
            <StatItem label="R²" value={angularDrift.r_squared?.toFixed(4)} />
            <StatItem 
              label="Mean Residual" 
              value={`${residualStats.angular?.mean_arcsec?.toFixed(4)} arcsec`}
            />
            <StatItem 
              label="Max Residual" 
              value={`${residualStats.angular?.max_arcsec?.toFixed(4)} arcsec`}
              highlight={true}
            />
          </div>
        </div>
      )}
      
      {distanceDrift.drift_rate !== undefined && (
        <div style={styles.section}>
          <h4 style={styles.sectionTitle}>Distance Drift</h4>
          <div style={styles.grid}>
            <StatItem 
              label="Drift Rate" 
              value={`${distanceDrift.drift_rate?.toFixed(6)} ${distanceDrift.drift_rate_units}`}
              highlight={true}
            />
            <StatItem label="R²" value={distanceDrift.r_squared?.toFixed(4)} />
            <StatItem 
              label="Mean Residual" 
              value={`${residualStats.distance?.mean_au?.toFixed(6)} AU`}
            />
            <StatItem 
              label="Max Residual" 
              value={`${residualStats.distance?.max_au?.toFixed(6)} AU`}
              highlight={true}
            />
          </div>
        </div>
      )}
      
      <div style={styles.statusSection}>
        <div style={styles.statusBadge}>
          ✓ Comparison Complete
        </div>
      </div>
    </div>
  );
}

function StatItem({ label, value, highlight }) {
  return (
    <div style={styles.statItem}>
      <div style={styles.statLabel}>{label}</div>
      <div style={{...styles.statValue, ...(highlight ? styles.statValueHighlight : {})}}>
        {value || 'N/A'}
      </div>
    </div>
  );
}

const styles = {
  container: {
    backgroundColor: 'white',
    borderRadius: '8px',
    padding: '20px',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
  },
  title: {
    fontSize: '20px',
    fontWeight: 'bold',
    marginBottom: '20px',
    color: '#333',
    borderBottom: '2px solid #007bff',
    paddingBottom: '10px'
  },
  section: {
    marginBottom: '20px'
  },
  sectionTitle: {
    fontSize: '16px',
    fontWeight: '600',
    marginBottom: '10px',
    color: '#555'
  },
  grid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
    gap: '15px'
  },
  statItem: {
    display: 'flex',
    flexDirection: 'column',
    gap: '4px'
  },
  statLabel: {
    fontSize: '12px',
    color: '#777',
    textTransform: 'uppercase',
    letterSpacing: '0.5px'
  },
  statValue: {
    fontSize: '16px',
    color: '#333',
    fontWeight: '500'
  },
  statValueHighlight: {
    color: '#007bff',
    fontWeight: 'bold',
    fontSize: '18px'
  },
  statusSection: {
    marginTop: '20px',
    paddingTop: '20px',
    borderTop: '1px solid #eee',
    display: 'flex',
    justifyContent: 'center'
  },
  statusBadge: {
    padding: '10px 20px',
    backgroundColor: '#d4edda',
    color: '#155724',
    borderRadius: '4px',
    fontSize: '14px',
    fontWeight: '500',
    border: '1px solid #c3e6cb'
  }
};
