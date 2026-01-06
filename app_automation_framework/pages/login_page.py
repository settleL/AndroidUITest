from appium.webdriver.common.appiumby import AppiumBy
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.base_page import BasePage


class LoginPage(BasePage):
    """登录页面 - 只负责元素定位和单个操作"""

    # ========== 元素定位器（UI变了只改这里）==========
    QUICK_LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "快速登入")
    AGREE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "同意並繼續")
    

    # ========== 页面操作方法（每个方法只做一件事）==========
    def click_quick_login(self) -> bool:
        """点击快速登录"""
        return self.click(self.QUICK_LOGIN_BUTTON)

    def click_agree(self) -> bool:
        """点击同意并继续"""
        return self.click(self.AGREE_BUTTON)

    def click_agree_if_present(self) -> bool:
        """如果同意按钮存在则点击"""
        if self.is_element_present(self.AGREE_BUTTON, timeout=3):
            return self.click_agree()
        return True