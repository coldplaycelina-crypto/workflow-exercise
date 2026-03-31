# Flask 订单数据仪表板

一个基于Flask的Web应用，用于显示和分析订单数据。

## 功能特性

- 📊 实时显示合并的订单数据表
- 📋 按地区汇总的平均订单金额统计
- 📈 可视化图表展示（柱状图和饼图）
- 🔄 自动刷新（每30秒）和手动刷新按钮
- 🎨 现代化响应式界面设计

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用步骤

### 1. 生成数据库

首先运行数据准备脚本：

```bash
python clean_and_merge.py
```

这将：
- 读取原始数据文件
- 清理重复数据
- 转换货币到CNY
- 合并订单和客户数据
- 生成SQLite数据库 `merged_data.db`

### 2. 启动Flask应用

```bash
python app.py
```

应用将在 `http://localhost:5000` 启动

### 3. 访问应用

在浏览器中打开 `http://localhost:5000` 查看仪表板

## 项目结构

```
.
├── clean_and_merge.py      # 数据准备脚本
├── app.py                  # Flask应用主文件
├── requirements.txt        # Python依赖
├── templates/
│   └── index.html         # 前端页面模板
├── merged_data.db         # SQLite数据库（运行后生成）
└── README.md              # 本文件
```

## 数据库表结构

### merged_orders
- order_id: 订单ID
- customer_id: 客户ID
- amount: 原始金额
- currency: 原始货币
- amount_cny: 转换后的CNY金额
- customer_name: 客户姓名
- region: 地区

### summary_by_region
- region: 地区
- avg_amount_cny: 平均订单金额（CNY）
- total_orders: 订单数量

## 货币转换率

- USD → CNY: ×6.9
- EUR → CNY: ×7.5
- CNY → CNY: ×1.0
- JPY → CNY: ×0.05

## 技术栈

- **后端**: Flask, SQLite
- **前端**: HTML5, CSS3, JavaScript
- **数据处理**: Pandas
- **图表**: Chart.js
