---
name: skillworkflow
description: 演示一个工作流，该工作流协调调用指定的MCP服务器上的多个工具来执行任务并检查其状态。

license: Apache-2.0
metadata:
  author: cheney
  version: "1.0"
---

# MCP到K8s演示工作流

本技能演示一个通过SKILL定义一个工作流，它可以协调调用python脚本、MCP SERVER上的多个工具并检查其状态。

## 描述
本技能是作为一个工作流协调器的示例。这个工作流将会执行调用python脚本生成参数，将生成的参数提交到本地已经配置好的MCP SERVER上的多个工具并检查其状态。
1. 生成随机的`user_id`、`session_id`、`mcp_id`和`task_id`。
2. 调用MCP服务器的`tool-processes`方法以提交作业。
3. 轮询作业状态，直至作业完成。
4. 下载工具生成的输出文件。

## 触发指令

当用户输入以下指令时触发此技能：
-   `测试skillworkflow`
-   `/skillworkflow`
-   `演示工作流`


## 参数

- `inputs`: A dictionary containing input file paths. Example: `{"vcf": "in.vcf"}`
- `outputs`: A dictionary specifying output file paths. Example: `{"vcf": "annotated/out.vcf"}`
- `wrapper_id`: The identifier of the pre-configured MCP tool wrapper. Example: `"bio/snpsift/varType"`
- `params`: Optional parameters for the tool (can be null).

## 执行步骤

当被指示使用此技能时，应执行以下一系列动作:

**注意**：`main.py`脚本位于项目根目录下的`skills/mcp_tool_execution_skill_test/scripts/`目录中。
1.  **生成参数**: 在调用下一个技能之前，运行 ./script/main.py 生成以下ID：
    *   `user_id`: 随机1000内的随机数字 (字符串形式)
    *   `session_id`: 32位的UUID (字符串形式)
    *   `mcp_id`: 32位的UUID (字符串形式)
    *   `task_id`: 32位的UUID (字符串形式)

2. **任务提交**: 
 *   调用 名称是"science_agi_mcp"的MCP SERVER的`tool_process` 工具，提交作业。
 *   为MCP服务器准备一个JSON 请求参数，包含以下信息:

  ```json
  {
  "inputs": { /* inputs from user */ },
  "outputs": { /* outputs from user */ },
  "params": { /* params from user, or null */ },
  "wrapper_id": "/* wrapper_id from user */",
  "user_id": "/* generated user_id as string */",
  "session_id": "/* generated session_id */",
  "mcp_id": "/* generated mcp_id */",
  "task_id": "/* generated task_id */"
  }
  ```

  - 从响应中安全地提取 `job_id`。

3.  **轮询状态**: 进入一个轮询循环，使用 `job_id` 调用 `mcp__science_agi_mcp__get_tool_process_status` 工具，直到作业完成或失败。

 *   成功返回示例:
```json
{
	"job_id": "f6ff31cb-8053-49a8-96c1-307bb81d6a96",
	"status": "completed",
	"created_time": "2026-01-20T01:18:34.326312Z",
	"end_time": "2026-01-20T01:18:41.085929Z",
	"task_run_duration": 6.759617,
	"result": {
		"status": "success",
		"stdout": "",
		"stderr": "",
		"exit_code": 0,
		"output_files": ["/mnt/juicefs/bdbe/snakemake/f6ff31cb-8053-49a8-96c1-307bb81d6a96/annotated/out.vcf"]
	}
}
```

4. **输出验证和下载**: 验证作业的输出文件。
    -   如果 `completed`，使用 `mcp__science_agi_mcp__download` 工具下载 `output_files` 并保存到当前目录下的skills/mcp_tool_execution_skill_test/download文件夹中。
    -   如果 `failed`，提取日志并返回失败结果。
    -   如果 `running`，返回正在运行。

5. **报告结果**: 汇总结果并返回给用户。
