import os
import sys
from loguru import logger
from pathlib import Path


class Logger:
    """日志工具类"""
    
    def __init__(self, log_path="logs/app_automation.log", level="INFO"):
        # 创建日志目录
        log_dir = Path(log_path).parent
        log_dir.mkdir(parents=True, exist_ok=True)
        
        # 配置日志
        logger.remove()  # 移除默认配置
        
        # 控制台输出
        logger.add(
            sys.stdout,
            format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
            level=level
        )
        
        # 文件输出
        logger.add(
            log_path,
            rotation="10 MB",
            retention="5 days",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
            level=level
        )
        
        self.logger = logger
    
    def info(self, message):
        """信息级别日志"""
        self.logger.info(message)
    
    def debug(self, message):
        """调试级别日志"""
        self.logger.debug(message)
    
    def warning(self, message):
        """警告级别日志"""
        self.logger.warning(message)
    
    def error(self, message):
        """错误级别日志"""
        self.logger.error(message)
    
    def critical(self, message):
        """严重级别日志"""
        self.logger.critical(message)


# 全局日志实例
log = Logger()
