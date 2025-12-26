# 文件智能分析 MCP Server

本地文件系统智能分析工具，通过 MCP 协议为 AI 提供文件操作能力。

## 功能特性

### Tools（工具）
- **search_files**: 搜索匹配模式的文件
- **analyze_code**: 分析代码文件统计信息
- **read_file**: 安全读取文件内容

### Resources（资源）
- **file://tree**: 获取目录树结构

## 安装

```bash
# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 安装依赖
pip install -e .
```

## 使用

### 命令行测试
```bash
python -m file_analyzer_mcp.server
```

### Claude Desktop 集成
在 Claude Desktop 配置文件中添加：

**Mac**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "file-analyzer": {
      "command": "python",
      "args": ["-m", "file_analyzer_mcp.server"],
      "env": {
        "FILE_ANALYZER_WORK_DIR": "/your/target/directory"
      }
    }
  }
}
```

## 安全说明

- 默认只能访问配置的工作目录
- 禁止路径遍历攻击（../ 等）
- 二进制文件自动拒绝读取
