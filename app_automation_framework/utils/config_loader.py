import yaml
from pathlib import Path
from typing import Dict, Any
import os
import sys

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.logger import log


class ConfigLoader:
    """配置加载器"""
    
    def __init__(self, config_path=None):
        # 使用绝对路径
        if config_path is None:
            # 获取项目根目录
            base_dir = Path(__file__).parent.parent
            self.config_path = base_dir / "config" / "config.yaml"
        else:
            self.config_path = Path(config_path)
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """加载配置文件"""
        try:
            if not self.config_path.exists():
                log.warning(f"配置文件不存在: {self.config_path}")
                return {}
            
            with open(self.config_path, 'r', encoding='utf-8') as file:
                config = yaml.safe_load(file)
                log.info(f"配置文件加载成功: {self.config_path}")
                return config or {}
        except Exception as e:
            log.error(f"加载配置文件失败: {e}")
            return {}
    
    def get_device_config(self) -> Dict[str, Any]:
        """获取设备配置"""
        return self.config.get('device', {})
    
    def get_appium_config(self) -> Dict[str, Any]:
        """获取Appium配置"""
        return self.config.get('appium', {})
    
    def get_test_config(self) -> Dict[str, Any]:
        """获取测试配置"""
        return self.config.get('test', {})
    
    def get_log_config(self) -> Dict[str, Any]:
        """获取日志配置"""
        return self.config.get('log', {})
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取指定配置项"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k, {})
            else:
                return default
        
        return value if value != {} else default


# 全局配置实例
config_loader = ConfigLoader()