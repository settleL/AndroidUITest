# App自动化测试框架

基于Python和Page Object模式构建的App自动化测试框架

## 功能特性

- 🚀 基于Page Object设计模式
- 📱 支持Appium进行移动端自动化测试
- 🎯 支持Web自动化测试
- 📊 丰富的测试报告生成
- 🔧 灵活的配置管理
- 📝 日志记录和错误处理

## 项目结构

```
app_automation_framework/
├── pages/           # 页面对象类
├── tests/           # 测试用例
├── utils/           # 工具类
├── config/          # 配置文件
├── reports/         # 测试报告
├── screenshots/     # 截图文件
├── venv/            # 虚拟环境
├── requirements.txt # 依赖包
└── README.md        # 说明文档
```

## 安装依赖

```bash
# 激活虚拟环境
source venv/bin/activate

# 安装依赖包
pip install -r requirements.txt
```

## 使用说明

1. 配置设备信息和App信息
2. 编写页面对象类
3. 编写测试用例
4. 运行测试

## 运行测试

```bash
# 运行所有测试
pytest tests/

# 生成HTML报告
pytest tests/ --html=reports/report.html
```
