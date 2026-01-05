import unittest
from appium.webdriver.common.appiumby import AppiumBy
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage
from utils.logger import log
from utils.driver_manager import driver_manager


class TestQuickLogin(unittest.TestCase):
    """快速登录测试用例 - 使用Page Object模式"""

    def setUp(self):
        """测试前置：启动驱动"""
        self.driver = driver_manager.start_driver()

    def tearDown(self):
        """测试后置：退出驱动"""
        driver_manager.quit_driver()

    def test_quick_login_flow(self):
        """测试快速登录完整流程"""
        # 创建登录页面对象
        login_page = LoginPage()

        try:
            log.info("开始执行快速登录测试流程")

            # 执行完整的快速登录流程
            result = login_page.perform_quick_login_flow()

            # 验证流程是否成功完成
            assert result, "快速登录流程执行失败"

            log.info("快速登录测试执行成功")

        except Exception as e:
            log.error(f"测试执行失败: {e}")
            # 失败时截图
            login_page.take_screenshot("quick_login_failure")
            raise

    def test_quick_login_step_by_step(self):
        """分步测试快速登录流程"""
        login_page = LoginPage()

        try:
            log.info("开始分步测试快速登录流程")

            # 步骤1: 点击快速登入
            assert login_page.click_quick_login(), "点击快速登入失败"

            # 步骤2: 点击同意並繼續
            assert login_page.click_agree(), "点击同意並繼續失败"

            # 步骤3-13: 点击各种ImageView
            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(0)")
            ), "点击第一个ImageView失败"
            assert login_page.click(
                (AppiumBy.CLASS_NAME, "android.widget.ImageView")
            ), "点击ImageView失败"
            assert login_page.click(
                (AppiumBy.CLASS_NAME, "android.widget.ImageView")
            ), "再次点击ImageView失败"
            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(7)")
            ), "点击第7个ImageView失败"

            # 获取设备信息
            status = login_page.get_device_status()
            log.info(f"设备状态: {status}")

            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(8)")
            ), "点击第8个ImageView失败"

            current_package = login_page.get_current_package()
            log.info(f"当前包名: {current_package}")

            caps = login_page.get_desired_capabilities()
            log.info(f"设备能力: {caps}")

            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(1)")
            ), "点击第1个ImageView失败"
            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(1)")
            ), "再次点击第1个ImageView失败"
            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(18)")
            ), "点击第18个ImageView失败"
            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(21)")
            ), "点击第21个ImageView失败"
            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(3)")
            ), "点击第3个ImageView失败"
            assert login_page.click(
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(2)")
            ), "点击第2个ImageView失败"

            # 步骤14: 相册选择流程
            assert login_page.click_from_album(), "点击從相簿選擇失败"
            assert login_page.click_permission_allow(), "点击权限允许按钮失败"
            assert login_page.click_album_thumbnail(6), "点击相册第6个缩略图失败"
            assert login_page.click_album_select(), "点击选择按钮失败"
            assert login_page.click_submit(), "点击提交按钮失败"

            log.info("分步快速登录测试执行成功")

        except Exception as e:
            log.error(f"分步测试执行失败: {e}")
            login_page.take_screenshot("quick_login_step_failure")
            raise


if __name__ == "__main__":
    unittest.main()