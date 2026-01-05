# App自动化测试框架

基于Python和Page Object模式构建的Android App自动化测试框架

## 功能特性

- 基于Page Object设计模式
- 支持Appium进行移动端自动化测试
- BeautifulReport生成美观的测试报告
- 灵活的配置管理
- 日志记录和错误处理

## 项目结构

```
app_automation_framework/
├── pages/           # 页面对象类
├── tests/           # 测试用例
├── utils/           # 工具类
├── config/          # 配置文件
├── reports/         # 测试报告
├── screenshots/     # 截图文件
├── requirements.txt # 依赖包
└── README.md        # 说明文档
```

## 环境配置

```bash
# 创建虚拟环境
python3 -m venv .venv

# 激活虚拟环境
source .venv/bin/activate

# 安装依赖包
pip install -r requirements.txt
```

## 使用说明

1. 配置 `config/config.yaml` 中的设备信息和App信息
2. 在 `pages/` 目录编写页面对象类
3. 在 `tests/` 目录编写测试用例
4. 运行测试

## 运行测试

```bash
# 使用BeautifulReport运行测试
python run_tests_beautifulReport.py

# 使用pytest运行测试
pytest tests/ -v

# pytest生成HTML报告
pytest tests/ --html=reports/report.html --self-contained-html
```

## 测试报告

运行测试后，报告生成在 `reports/` 目录下，使用浏览器打开 `report_xxx.html` 查看。
