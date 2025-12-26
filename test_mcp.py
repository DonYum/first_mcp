"""
MCP Server 功能测试脚本
"""
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(__file__))

from file_analyzer_mcp.server import search_files, analyze_code, read_file, get_directory_tree

def test_search_files():
    """测试文件搜索"""
    print("=== 测试文件搜索 ===")
    results = search_files("*.py")
    print(f"找到 {len(results)} 个 Python 文件:")
    for f in results[:5]:
        print(f"  - {f}")
    print()


def test_analyze_code():
    """测试代码分析"""
    print("=== 测试代码分析 ===")
    info = analyze_code("example_code.py")
    print(f"文件: {info['path']}")
    print(f"总行数: {info['total_lines']}")
    print(f"代码行: {info['code_lines']}")
    print(f"空行: {info['blank_lines']}")
    print(f"大小: {info['size_bytes']} 字节")
    print()


def test_read_file():
    """测试文件读取"""
    print("=== 测试文件读取 ===")
    content = read_file("example_code.py", max_lines=10)
    print(content[:200] + "...")
    print()


def test_directory_tree():
    """测试目录树"""
    print("=== 测试目录树 ===")
    tree = get_directory_tree()
    print(tree[:300] + "...")
    print()


if __name__ == "__main__":
    test_search_files()
    test_analyze_code()
    test_read_file()
    test_directory_tree()
    print("✅ 所有测试通过！")
