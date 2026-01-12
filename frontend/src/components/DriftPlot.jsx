import React, { useEffect, useRef } from 'react';

/**
 * Component for displaying drift plot using Chart.js.
 */
export default function DriftPlot({ timeseries }) {
  const canvasRef = useRef(null);
  const chartRef = useRef(null);
  
  useEffect(() => {
    if (!timeseries || timeseries.length === 0) return;
    
    // Dynamically import Chart.js
    import('chart.js/auto').then((ChartModule) => {
      const Chart = ChartModule.default;
      
      // Destroy previous chart if exists
      if (chartRef.current) {
        chartRef.current.destroy();
      }
      
      const ctx = canvasRef.current.getContext('2d');
      
      // Prepare data
      const labels = timeseries.map(p => p.time_iso || p.elapsed_days.toFixed(2));
      const residuals = timeseries.map(p => 
        p.residual_angular_arcsec || p.residual_distance_au || 0
      );
      
      // Determine y-axis label
      const hasAngular = timeseries[0]?.residual_angular_arcsec !== undefined;
      const yAxisLabel = hasAngular ? 'Residual (arcsec)' : 'Residual (AU)';
      
      chartRef.current = new Chart(ctx, {
        type: 'line',
        data: {
          labels: labels,
          datasets: [{
            label: 'Drift',
            data: residuals,
            borderColor: '#007bff',
            backgroundColor: 'rgba(0, 123, 255, 0.1)',
            borderWidth: 2,
            pointRadius: 3,
            tension: 0.1
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: {
              display: true,
              position: 'top'
            },
            title: {
              display: true,
              text: 'Residual Drift Over Time',
              font: {
                size: 16,
                weight: 'bold'
              }
            }
          },
          scales: {
            x: {
              title: {
                display: true,
                text: 'Time',
                font: {
                  size: 14
                }
              },
              ticks: {
                maxRotation: 45,
                minRotation: 45
              }
            },
            y: {
              title: {
                display: true,
                text: yAxisLabel,
                font: {
                  size: 14
                }
              },
              beginAtZero: true
            }
          }
        }
      });
    });
    
    return () => {
      if (chartRef.current) {
        chartRef.current.destroy();
      }
    };
  }, [timeseries]);
  
  if (!timeseries || timeseries.length === 0) {
    return <div style={styles.noData}>No data to display</div>;
  }
  
  return (
    <div style={styles.container}>
      <canvas ref={canvasRef} style={styles.canvas}></canvas>
    </div>
  );
}

const styles = {
  container: {
    width: '100%',
    height: '400px',
    padding: '20px',
    backgroundColor: 'white',
    borderRadius: '8px',
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
  },
  canvas: {
    width: '100%',
    height: '100%'
  },
  noData: {
    padding: '20px',
    textAlign: 'center',
    color: '#999',
    fontSize: '16px'
  }
};
