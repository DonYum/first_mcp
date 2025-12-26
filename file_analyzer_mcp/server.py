"""
文件智能分析 MCP Server
提供文件搜索、代码分析、目录结构查询能力
"""
import os
import glob
import json
from pathlib import Path
from typing import Any
from mcp.server.fastmcp import FastMCP

# 初始化 MCP Server
mcp = FastMCP("file-analyzer")

# 工作目录（默认当前目录，可通过环境变量配置）
WORK_DIR = os.getenv("FILE_ANALYZER_WORK_DIR", os.getcwd())

# 安全检查：防止路径遍历攻击
def is_safe_path(path: str) -> bool:
    """检查路径是否安全（在工作目录内）"""
    try:
        resolved = Path(path).resolve()
        work_dir = Path(WORK_DIR).resolve()
        return resolved.is_relative_to(work_dir)
    except (ValueError, OSError):
        return False


# ========== Tools（工具层） ==========

@mcp.tool()
def search_files(pattern: str, max_results: int = 50) -> list[str]:
    """
    搜索匹配模式的文件

    参数:
        pattern: glob模式，如 "*.py", "src/**/*.js"
        max_results: 最大返回数量

    返回:
        匹配的文件路径列表（相对路径）
    """
    if ".." in pattern:
        raise ValueError("不允许路径遍历")

    search_path = os.path.join(WORK_DIR, pattern)
    matches = glob.glob(search_path, recursive=True)

    # 转换为相对路径
    results = [os.path.relpath(m, WORK_DIR) for m in matches[:max_results]]
    return results


@mcp.tool()
def analyze_code(file_path: str) -> dict[str, Any]:
    """
    分析代码文件统计信息

    参数:
        file_path: 文件相对路径

    返回:
        包含行数、大小、扩展名等信息的字典
    """
    full_path = os.path.join(WORK_DIR, file_path)

    if not is_safe_path(full_path):
        raise ValueError("不允许访问工作目录外的文件")

    if not os.path.isfile(full_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")

    # 统计信息
    stat = os.stat(full_path)

    # 读取内容统计行数
    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            code_lines = [l for l in lines if l.strip() and not l.strip().startswith('#')]

        return {
            "path": file_path,
            "size_bytes": stat.st_size,
            "total_lines": len(lines),
            "code_lines": len(code_lines),
            "blank_lines": len(lines) - len(code_lines),
            "extension": Path(file_path).suffix,
            "modified_time": stat.st_mtime,
        }
    except UnicodeDecodeError:
        return {
            "path": file_path,
            "size_bytes": stat.st_size,
            "extension": Path(file_path).suffix,
            "error": "二进制文件或编码不支持"
        }


@mcp.tool()
def read_file(file_path: str, max_lines: int = 1000) -> str:
    """
    安全读取文件内容

    参数:
        file_path: 文件相对路径
        max_lines: 最大读取行数

    返回:
        文件内容（文本）
    """
    full_path = os.path.join(WORK_DIR, file_path)

    if not is_safe_path(full_path):
        raise ValueError("不允许访问工作目录外的文件")

    if not os.path.isfile(full_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")

    # 检查文件大小（限制10MB）
    if os.path.getsize(full_path) > 10 * 1024 * 1024:
        raise ValueError("文件过大（超过10MB）")

    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            lines = [f.readline() for _ in range(max_lines)]
            content = ''.join(lines)

            if f.readline():  # 还有更多内容
                content += f"\n... (已截断，仅显示前{max_lines}行)"

            return content
    except UnicodeDecodeError:
        raise ValueError("无法读取二进制文件")


# ========== Resources（资源层） ==========

@mcp.resource("file://tree")
def get_directory_tree() -> str:
    """
    获取工作目录的树形结构

    返回:
        JSON格式的目录树
    """
    def build_tree(path: Path, max_depth: int = 3, current_depth: int = 0) -> dict:
        """递归构建目录树"""
        if current_depth >= max_depth:
            return {"name": path.name, "type": "directory", "truncated": True}

        if path.is_file():
            return {
                "name": path.name,
                "type": "file",
                "size": path.stat().st_size,
                "extension": path.suffix
            }

        children = []
        try:
            for item in sorted(path.iterdir()):
                # 跳过隐藏文件和常见忽略目录
                if item.name.startswith('.') or item.name in ['node_modules', '__pycache__', 'venv']:
                    continue
                children.append(build_tree(item, max_depth, current_depth + 1))
        except PermissionError:
            pass

        return {
            "name": path.name or "root",
            "type": "directory",
            "children": children
        }

    tree = build_tree(Path(WORK_DIR))
    return json.dumps(tree, indent=2, ensure_ascii=False)


def main():
    """启动 MCP Server"""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
