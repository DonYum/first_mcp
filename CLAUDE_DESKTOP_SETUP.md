# Claude Desktop 集成指南

## 配置步骤

### 1. 找到配置文件

根据操作系统找到 Claude Desktop 配置文件：

**Mac:**
```bash
~/Library/Application Support/Claude/claude_desktop_config.json
```

**Windows:**
```
%APPDATA%\Claude\claude_desktop_config.json
```

### 2. 编辑配置文件

在配置文件中添加 MCP Server 配置：

```json
{
  "mcpServers": {
    "file-analyzer": {
      "command": "python",
      "args": [
        "-m",
        "file_analyzer_mcp.server"
      ],
      "env": {
        "FILE_ANALYZER_WORK_DIR": "/Users/yunfeng/Bench/ai_test/first_mcp"
      }
    }
  }
}
```

**重要参数说明:**
- `command`: Python 解释器路径（可用 `which python` 查看完整路径）
- `args`: 启动参数，`-m file_analyzer_mcp.server` 表示运行该模块
- `FILE_ANALYZER_WORK_DIR`: **必须修改为你要分析的目录**

### 3. 确认Python路径

获取当前Python路径：
```bash
which python
# 或
which python3
```

如果使用虚拟环境，需要使用虚拟环境中的Python路径：
```bash
# 示例
/Users/yunfeng/Bench/ai_test/first_mcp/venv/bin/python
```

### 4. 重启 Claude Desktop

保存配置后，**完全退出并重新启动** Claude Desktop。

### 5. 验证连接

在 Claude Desktop 中测试：

```
请使用 file-analyzer 工具搜索所有 Python 文件
```

或者：

```
帮我分析 example_code.py 这个文件的代码统计信息
```

## 可用命令示例

### 搜索文件
```
搜索所有 .md 文件
搜索 src 目录下的 JavaScript 文件
```

### 分析代码
```
分析 example_code.py 的代码行数和结构
对比 fileA.py 和 fileB.py 的代码量
```

### 读取文件
```
读取 README.md 的内容
显示 config.json 文件
```

### 获取目录结构
```
显示项目的目录树结构
列出所有文件和文件夹
```

## 故障排查

### MCP Server 未显示
1. 检查配置文件 JSON 格式是否正确
2. 确认 Python 路径正确
3. 查看 Claude Desktop 日志（Help -> View Logs）

### 权限错误
- 确保 `FILE_ANALYZER_WORK_DIR` 路径存在且有读取权限
- macOS 需要授予 Claude Desktop 文件访问权限

### 找不到模块
```bash
# 重新安装
cd /Users/yunfeng/Bench/ai_test/first_mcp
pip install -e .
```

## 安全提示

⚠️ **MCP Server 只能访问 `FILE_ANALYZER_WORK_DIR` 配置的目录**
- 内置路径遍历防护
- 大文件（>10MB）自动拒绝
- 二进制文件不可读取
