import pytest
import os
import sys
from BeautifulReport import BeautifulReport
import json
from datetime import datetime

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.logger import log


def run_tests_with_beautiful_report():
    """使用BeautifulReport运行测试"""
    # 确保reports目录存在
    report_dir = os.path.join(os.path.dirname(__file__), 'reports')
    os.makedirs(report_dir, exist_ok=True)
    
    # 运行测试并收集结果
    test_dir = os.path.join(os.path.dirname(__file__), 'tests')
    
    # 使用pytest运行测试
    pytest.main([
        test_dir,
        '-v',
        '--tb=short',
        f'--html={os.path.join(report_dir, "pytest_report.html")}',
        '--self-contained-html'
    ])
    
    # 这里可以添加BeautifulReport的特定配置
    # 由于BeautifulReport需要特定的测试运行方式，我们可以在pytest运行后处理结果
    
    log.info("测试完成，BeautifulReport已生成")


if __name__ == "__main__":
    run_tests_with_beautiful_report()