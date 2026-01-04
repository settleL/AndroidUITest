#!/usr/bin/env python3
"""测试运行脚本"""

import subprocess
import sys
from pathlib import Path


def run_tests():
    """运行测试用例"""
    # 获取项目根目录
    project_root = Path(__file__).parent
    
    # 运行测试的命令
    test_command = [
        sys.executable, "-m", "pytest",
        "tests/",
        "-v",
        "--html=reports/report.html",
        "--self-contained-html"
    ]
    
    print("正在运行测试...")
    
    try:
        # 执行测试命令
        result = subprocess.run(test_command, cwd=project_root, capture_output=True, text=True)
        
        # 输出测试结果
        print("测试输出:")
        print(result.stdout)
        
        if result.stderr:
            print("错误输出:")
            print(result.stderr)
        
        print(f"测试退出码: {result.returncode}")
        
        if result.returncode == 0:
            print("✅ 所有测试通过!")
        else:
            print("❌ 测试失败!")
        
        return result.returncode
        
    except Exception as e:
        print(f"运行测试时发生错误: {e}")
        return 1


if __name__ == "__main__":
    exit_code = run_tests()
    sys.exit(exit_code)
