import unittest
import os
import sys
from BeautifulReport import BeautifulReport
from datetime import datetime

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.logger import log


def run_tests_with_beautiful_report():
    """使用BeautifulReport运行测试"""
    report_dir = os.path.join(os.path.dirname(__file__), 'reports')
    os.makedirs(report_dir, exist_ok=True)

    test_dir = os.path.join(os.path.dirname(__file__), 'tests')

    # 使用unittest发现并加载测试
    test_suite = unittest.defaultTestLoader.discover(test_dir, pattern='test_*.py')

    # 使用BeautifulReport生成报告
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    result = BeautifulReport(test_suite)
    result.report(
        filename=f'report_{timestamp}',
        description='Android UI 自动化测试报告',
        report_dir=report_dir
    )

    log.info(f"测试完成，BeautifulReport已生成: {report_dir}/report_{timestamp}.html")


if __name__ == "__main__":
    run_tests_with_beautiful_report()