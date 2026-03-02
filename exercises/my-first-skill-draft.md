---
name: "secret-scanner"
description: "当用户提到硬编码密码、密钥、secret、token、API key，或要求检查代码安全、扫描敏感信息时触发。"
---

# 硬编码敏感信息扫描

## 目标
扫描代码中硬编码的密码、密钥、token 等敏感信息，并给出具体的修复建议。

## 扫描范围
- 用户指定的文件或目录
- 若未指定，扫描当前项目的所有代码文件（排除 node_modules、.git、dist）

## 要找什么

### 高危模式（必须报告）
- 形如 `password = "xxx"`、`pwd = "xxx"` 的赋值
- 形如 `api_key = "xxx"`、`apiKey = "xxx"` 的赋值
- 形如 `secret = "xxx"`、`token = "xxx"` 的赋值
- 连接字符串中含有明文密码：`mysql://user:password@host`
- AWS/阿里云/腾讯云的 AccessKey 特征字符串

### 中危模式（提示注意）
- 注释中出现 password、secret、key 等词（可能是遗留测试数据）
- 测试文件中的硬编码凭据（虽然是测试，但仍有泄漏风险）

### 排除规则
- 值为占位符的不报告：`password = "your_password_here"`、`= "***"`、`= "changeme"`
- 值为环境变量引用的不报告：`password = os.environ["PASSWORD"]`

## 执行步骤

1. 用 Grep 工具搜索上述高危模式
2. 对每个命中项，读取上下文（前后 3 行）判断是否为真实硬编码
3. 排除误报后，整理问题清单

## 输出格式

### 扫描结果摘要
- 扫描文件数
- 发现问题数（高危 / 中危）

### 问题清单
每条问题包含：
- 文件路径 + 行号
- 问题代码片段
- 风险说明
- 修复建议（用环境变量替代的示例代码）

### 示例修复建议
```python
# 危险：硬编码
API_KEY = "sk-abc123xyz"

# 安全：改用环境变量
import os
API_KEY = os.environ.get("API_KEY")
```
