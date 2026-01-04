from appium.webdriver.common.appiumby import AppiumBy
from typing import Tuple, Optional
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.driver_manager import driver_manager
from utils.logger import log
from pages.base_page import BasePage


class LoginPage(BasePage):
    """登录页面对象类"""
    
    # 页面元素定位器
    QUICK_LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "快速登入")
    AGREE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "同意並繼續")
    FROM_ALBUM_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "從相簿選擇")
    SUBMIT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "提交")
    PERMISSION_ALLOW_BUTTON = (AppiumBy.ID, "com.lbe.security.miui:id/permission_allow_foreground_only_button")
    ALBUM_SELECT_BUTTON = (AppiumBy.ID, "com.google.android.documentsui:id/action_menu_select")
    
    def __init__(self):
        super().__init__()
    
    def click_quick_login(self) -> bool:
        """点击快速登录按钮"""
        return self.click(self.QUICK_LOGIN_BUTTON)
    
    def click_agree(self) -> bool:
        """点击同意并继续按钮"""
        return self.click(self.AGREE_BUTTON)
    
    def click_from_album(self) -> bool:
        """点击从相簿选择"""
        return self.click(self.FROM_ALBUM_BUTTON)
    
    def click_permission_allow(self) -> bool:
        """点击权限允许按钮"""
        return self.click(self.PERMISSION_ALLOW_BUTTON)
    
    def click_album_thumbnail(self, instance: int) -> bool:
        """点击相册缩略图"""
        locator = (AppiumBy.ANDROID_UIAUTOMATOR, 
                  f"new UiSelector().resourceId(\"com.google.android.documentsui:id/icon_thumb\").instance({instance})")
        return self.click(locator)
    
    def click_album_select(self) -> bool:
        """点击相册选择按钮"""
        return self.click(self.ALBUM_SELECT_BUTTON)
    
    def click_submit(self) -> bool:
        """点击提交按钮"""
        return self.click(self.SUBMIT_BUTTON)
    
    def get_device_status(self) -> Optional[dict]:
        """获取设备状态"""
        if self.driver:
            try:
                return self.driver.get_status()
            except Exception as e:
                log.error(f"获取设备状态失败: {e}")
        return None
    
    def get_current_package(self) -> Optional[str]:
        """获取当前包名"""
        if self.driver:
            try:
                return self.driver.execute_script('mobile:getCurrentPackage')
            except Exception as e:
                log.error(f"获取当前包名失败: {e}")
        return None
    
    def get_desired_capabilities(self) -> Optional[dict]:
        """获取设备能力信息"""
        if self.driver:
            try:
                return self.driver.desired_capabilities()
            except Exception as e:
                log.error(f"获取设备能力信息失败: {e}")
        return None
    
    def perform_quick_login_flow(self) -> bool:
        """执行完整的快速登录流程"""
        try:
            # 快速登录流程
            if not self.click_quick_login():
                return False
            
            if not self.click_agree():
                return False
            
            # 点击各种ImageView - 直接在业务流程中使用基础类的click方法
            image_view_selectors = [
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(0)"),
                (AppiumBy.CLASS_NAME, "android.widget.ImageView"),
                (AppiumBy.CLASS_NAME, "android.widget.ImageView"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(7)"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(8)"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(1)"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(1)"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(18)"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(21)"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(3)"),
                (AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().className(\"android.widget.ImageView\").instance(2)")
            ]
            
            for selector in image_view_selectors:
                if not self.click(selector):
                    return False
            
            # 获取设备信息
            self.get_device_status()
            self.get_current_package()
            self.get_desired_capabilities()
            
            # 相册选择流程
            if not self.click_from_album():
                return False
            
            if not self.click_permission_allow():
                return False
            
            if not self.click_album_thumbnail(6):
                return False
            
            if not self.click_album_select():
                return False
            
            if not self.click_submit():
                return False
            
            return True
            
        except Exception as e:
            log.error(f"执行快速登录流程失败: {e}")
            return False