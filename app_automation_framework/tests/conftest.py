import pytest
from appium.webdriver.common.appiumby import AppiumBy
import sys
import os
from datetime import datetime

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.driver_manager import driver_manager
from utils.logger import log


@pytest.fixture(scope="function")
def setup_driver():
    """测试用例前置和后置处理"""
    # 启动驱动
    driver = driver_manager.start_driver()
    yield driver
    
    # 测试结束后退出驱动
    driver_manager.quit_driver()


@pytest.fixture(scope="function")
def take_screenshot_on_failure(request):
    """测试失败时截图"""
    yield
    
    # 如果测试失败，截图
    if request.node.rep_call.failed:
        test_name = request.node.name
        driver_manager.take_screenshot(f"failure_{test_name}")


# Hook函数，用于处理测试结果
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """获取测试结果"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

# BeautifulReport 配置
def pytest_configure(config):
    """配置BeautifulReport"""
    # 确保reports目录存在
    report_dir = os.path.join(os.path.dirname(__file__), '..', 'reports')
    os.makedirs(report_dir, exist_ok=True)
    
    # 设置HTML报告路径
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    html_report = os.path.join(report_dir, f'report_{timestamp}.html')
    config.option.htmlpath = html_report


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """生成BeautifulReport终端摘要"""
    passed = len(terminalreporter.stats.get('passed', []))
    failed = len(terminalreporter.stats.get('failed', []))
    skipped = len(terminalreporter.stats.get('skipped', []))
    error = len(terminalreporter.stats.get('error', []))
    total = passed + failed + skipped + error
    
    log.info(f"测试结果: 通过 {passed}, 失败 {failed}, 跳过 {skipped}, 错误 {error}, 总计 {total}")


# 生成JSON报告用于BeautifulReport
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_protocol(item, nextitem):
    """生成测试协议数据"""
    outcome = yield
    result = outcome.get_result()
    
    if result:
        # 收集测试用例信息
        test_info = {
            'name': item.name,
            'nodeid': item.nodeid,
            'location': str(item.location),
            'keywords': dict(item.keywords),
            'outcome': result.outcome,
            'duration': result.duration,
            'when': result.when
        }
        
        # 保存到全局配置中供BeautifulReport使用
        if not hasattr(item.config, 'test_results'):
            item.config.test_results = []
        item.config.test_results.append(test_info)


# 测试用例级别的setup和teardown
@pytest.fixture(autouse=True)
def test_setup_teardown(request):
    """每个测试用例的setup和teardown"""
    log.info(f"开始执行测试: {request.node.name}")
    yield
    log.info(f"测试结束: {request.node.name}")