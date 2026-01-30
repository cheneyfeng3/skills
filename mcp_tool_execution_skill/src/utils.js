/**
 * Utility functions for MCP tool execution
 */

function formatOutput(data) {
  return JSON.stringify(data, null, 2);
}

function validateConfig(config) {
  // 验证配置对象
  if (!config) {
    throw new Error('Configuration is required');
  }
  
  return true;
}

function handleError(error) {
  console.error('An error occurred:', error.message);
  return {
    success: false,
    error: error.message
  };
}

module.exports = {
  utils: {
    formatOutput,
    validateConfig,
    handleError
  }
};