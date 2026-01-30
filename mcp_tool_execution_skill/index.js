#!/usr/bin/env node

const { executeSkill } = require('./src/main');

// 获取命令行参数
const args = process.argv.slice(2);

async function main() {
  try {
    console.log('MCP Tool Execution Skill');
    console.log('Processing with arguments:', args);
    
    // 执行主要功能
    const result = await executeSkill(args);
    console.log('Result:', result);
  } catch (error) {
    console.error('Error executing skill:', error.message);
    process.exit(1);
  }
}

if (require.main === module) {
  main();
}

module.exports = main;