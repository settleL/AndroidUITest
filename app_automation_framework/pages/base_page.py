from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from typing import Tuple, List, Optional
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.driver_manager import driver_manager
from utils.logger import log


class BasePage:
    """页面基类，提供通用的元素操作方法"""
    
    def __init__(self):
        self.driver: Optional[WebDriver] = driver_manager.driver
    
    def find_element(self, locator: Tuple[str, str], timeout: int = 10) -> Optional[WebDriver._web_element_cls]:
        """查找元素"""
        if not self.driver:
            log.error("Driver未初始化")
            return None
        
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.presence_of_element_located(locator))
        except Exception as e:
            log.error(f"查找元素失败: {locator}, 错误: {e}")
            return None
    
    def find_elements(self, locator: Tuple[str, str], timeout: int = 10) -> List[WebDriver._web_element_cls]:
        """查找多个元素"""
        if not self.driver:
            log.error("Driver未初始化")
            return []
        
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.presence_of_all_elements_located(locator))
        except Exception as e:
            log.error(f"查找多个元素失败: {locator}, 错误: {e}")
            return []
    
    def click(self, locator: Tuple[str, str], timeout: int = 10) -> bool:
        """点击元素"""
        element = self.find_element(locator, timeout)
        if element:
            try:
                element.click()
                log.info(f"点击元素成功: {locator}")
                return True
            except Exception as e:
                log.error(f"点击元素失败: {locator}, 错误: {e}")
        return False
    
    def send_keys(self, locator: Tuple[str, str], text: str, timeout: int = 10) -> bool:
        """输入文本"""
        element = self.find_element(locator, timeout)
        if element:
            try:
                element.clear()
                element.send_keys(text)
                log.info(f"输入文本成功: {locator}, 文本: {text}")
                return True
            except Exception as e:
                log.error(f"输入文本失败: {locator}, 错误: {e}")
        return False
    
    def get_text(self, locator: Tuple[str, str], timeout: int = 10) -> Optional[str]:
        """获取元素文本"""
        element = self.find_element(locator, timeout)
        if element:
            try:
                text = element.text
                log.info(f"获取文本成功: {locator}, 文本: {text}")
                return text
            except Exception as e:
                log.error(f"获取文本失败: {locator}, 错误: {e}")
        return None
    
    def is_element_present(self, locator: Tuple[str, str], timeout: int = 5) -> bool:
        """检查元素是否存在"""
        element = self.find_element(locator, timeout)
        return element is not None
    
    def wait_until(self, condition, timeout: int = 10, message: str = "") -> bool:
        """等待条件成立"""
        if not self.driver:
            log.error("Driver未初始化")
            return False
        
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(condition, message)
            return True
        except Exception as e:
            log.error(f"等待条件失败: {e}")
            return False
    
    def take_screenshot(self, name: str) -> bool:
        """截图"""
        if not self.driver:
            log.error("Driver未初始化")
            return False
        
        try:
            return driver_manager.take_screenshot(name)
        except Exception as e:
            log.error(f"截图失败: {e}")
            return False
    
    def scroll_to_element(self, locator: Tuple[str, str]) -> bool:
        """滚动到元素"""
        if not self.driver:
            log.error("Driver未初始化")
            return False
        
        try:
            element = self.find_element(locator)
            if element:
                self.driver.execute_script("arguments[0].scrollIntoView();", element)
                return True
        except Exception as e:
            log.error(f"滚动到元素失败: {e}")
        return False
    
    def swipe(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: int = 1000) -> bool:
        """滑动操作"""
        if not self.driver:
            log.error("Driver未初始化")
            return False
        
        try:
            self.driver.swipe(start_x, start_y, end_x, end_y, duration)
            return True
        except Exception as e:
            log.error(f"滑动操作失败: {e}")
            return False