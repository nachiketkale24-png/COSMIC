/**
 * API service for communicating with the backend.
 */

const API_BASE_URL = 'http://localhost:8000';

export const api = {
  /**
   * Upload and compare two datasets.
   * 
   * @param {File} observedFile - Observed data file (CSV or FITS)
   * @param {File} modelFile - Model data file (CSV)
   * @param {Object} options - Additional options
   * @returns {Promise<Object>} Comparison results
   */
  async compare(observedFile, modelFile, options = {}) {
    const formData = new FormData();
    formData.append('observed_file', observedFile);
    formData.append('model_file', modelFile);
    
    if (options.objectName) {
      formData.append('object_name', options.objectName);
    }
    if (options.obsTimeFormat) {
      formData.append('obs_time_format', options.obsTimeFormat);
    }
    if (options.modelTimeFormat) {
      formData.append('model_time_format', options.modelTimeFormat);
    }
    if (options.toleranceDays !== undefined) {
      formData.append('tolerance_days', options.toleranceDays.toString());
    }
    
    const response = await fetch(`${API_BASE_URL}/compare`, {
      method: 'POST',
      body: formData,
    });
    
    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Comparison failed');
    }
    
    return response.json();
  },
  
  /**
   * Get stored comparison results.
   * 
   * @param {string} resultId - Result identifier
   * @returns {Promise<Object>} Stored results
   */
  async getResults(resultId) {
    const response = await fetch(`${API_BASE_URL}/results/${resultId}`);
    
    if (!response.ok) {
      throw new Error('Results not found');
    }
    
    return response.json();
  },
  
  /**
   * Health check.
   * 
   * @returns {Promise<Object>} Service status
   */
  async healthCheck() {
    const response = await fetch(`${API_BASE_URL}/`);
    return response.json();
  }
};
