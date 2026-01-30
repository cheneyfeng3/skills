import re
import yaml
from markdown import markdown

# 读取Markdown文件内容
with open('./mcp_tool_execution_skill/skill.md', 'r', encoding='utf-8') as file:
    md_content = file.read()

# 将Markdown转换为HTML（可选，取决于Markdown的具体结构）
html_content = markdown(md_content)

# 使用正则表达式提取技能信息（这里需要根据Markdown的具体格式调整）
skills = re.findall(r'## (.+?)\n(.*?)(?=\n##|$)', md_content, re.S)

# 构建YAML结构
yaml_data = {}
for skill_type, details in skills:
    items = re.findall(r'^- (.+)', details)
    yaml_data[skill_type.strip()] = [item.strip() for item in items]

# 写入YAML文件
with open('./mcp_tool_execution_skill/skills.yaml', 'w', encoding='utf-8') as file:
    yaml.dump(yaml_data, file, allow_unicode=True)
