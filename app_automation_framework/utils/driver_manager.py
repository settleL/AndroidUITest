from appium import webdriver
from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from typing import Dict, Any
import time
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config_loader import config_loader
from utils.logger import log


class DriverManager:
    """驱动管理器"""
    
    def __init__(self):
        self.driver: WebDriver = None
    
    def start_driver(self) -> WebDriver:
        """启动Appium驱动"""
        try:
            # 获取配置
            appium_config = config_loader.get_appium_config()
            device_config = config_loader.get_device_config()
            
            # Appium 2.x版本使用新的URL格式
            appium_url = f"http://{appium_config.get('host', '127.0.0.1')}:{appium_config.get('port', 4723)}"
            
            log.info(f"正在启动Appium驱动，URL: {appium_url}")
            log.info(f"设备配置: {device_config}")
            
            # 启动驱动 - Appium 2.x使用新的URL格式
            self.driver = webdriver.Remote(
                command_executor=appium_url,
                desired_capabilities=device_config
            )
            
            # 设置隐式等待
            test_config = config_loader.get_test_config()
            implicit_wait = test_config.get('implicit_wait', 10)
            self.driver.implicitly_wait(implicit_wait)
            
            log.info("Appium驱动启动成功")
            return self.driver
            
        except Exception as e:
            log.error(f"启动Appium驱动失败: {e}")
            raise
    
    def quit_driver(self):
        """退出驱动"""
        if self.driver:
            try:
                self.driver.quit()
                log.info("Appium驱动已退出")
            except Exception as e:
                log.error(f"退出驱动失败: {e}")
            finally:
                self.driver = None
    
    def take_screenshot(self, name: str) -> bool:
        """截图"""
        if not self.driver:
            log.error("Driver未初始化")
            return False
        
        try:
            # 创建截图目录
            test_config = config_loader.get_test_config()
            screenshot_path = test_config.get('screenshot_path', 'screenshots/')
            os.makedirs(screenshot_path, exist_ok=True)
            
            # 生成文件名
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"{screenshot_path}{name}_{timestamp}.png"
            
            # 截图
            self.driver.save_screenshot(filename)
            log.info(f"截图成功: {filename}")
            return True
            
        except Exception as e:
            log.error(f"截图失败: {e}")
            return False
    
    def wait_for_element(self, locator, timeout: int = 10) -> bool:
        """等待元素出现"""
        if not self.driver:
            log.error("Driver未初始化")
            return False
        
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.presence_of_element_located(locator))
            return True
        except Exception as e:
            log.error(f"等待元素超时: {locator}, 错误: {e}")
            return False


# 全局驱动管理器实例
driver_manager = DriverManager()