import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage
from utils.driver_manager import driver_manager
from utils.logger import log


class TestQuickLogin(unittest.TestCase):
    """快速登录测试"""

    def setUp(self):
        """测试前置：启动驱动"""
        self.driver = driver_manager.start_driver()
        self.login_page = LoginPage()

    def tearDown(self):
        """测试后置：退出驱动"""
        driver_manager.quit_driver()

    def test_quick_login_flow(self):
        """测试快速登录：点击登录并同意协议"""
        log.info("开始执行快速登录测试")

        # 点击快速登录
        self.assertTrue(self.login_page.click_quick_login(), "点击快速登录失败")

        # 如果同意按钮存在则点击
        self.assertTrue(self.login_page.click_agree_if_present(), "点击同意失败")

        log.info("快速登录测试完成")


if __name__ == "__main__":
    unittest.main()
