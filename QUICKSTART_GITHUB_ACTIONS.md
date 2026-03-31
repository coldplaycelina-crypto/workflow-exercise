# 🚀 GitHub Actions 快速入门

## 3分钟配置自动化数据库更新

---

## ✅ 已完成的文件

```
✅ .github/workflows/update_database.yml  # GitHub Actions工作流
✅ data/order.txt                          # 订单数据
✅ data/customer.txt                       # 客户数据
✅ clean_and_merge.py                      # 数据处理脚本（已更新支持环境变量）
✅ .gitignore                              # Git忽略文件配置
✅ GITHUB_ACTIONS_GUIDE.md                 # 详细使用指南
```

---

## 📋 需要满足的要求

| 要求 | 状态 | 说明 |
|------|------|------|
| ✅ 触发条件 | 已完成 | 当data/文件夹中的文件被推送时触发 |
| ✅ 运行clean_and_merge | 已完成 | 工作流会自动运行数据清洗脚本 |
| ✅ Python 3.12 | 已完成 | 使用Python 3.12环境 |
| ✅ 安装依赖包 | 已完成 | 自动安装pandas、flask、sqlite3 |

---

## 🔧 配置步骤（3步）

### 第1步：推送到GitHub

```bash
cd c:/Users/Celina/CodeBuddy/20260331192150

# 初始化Git仓库（如果还没有）
git init

# 添加所有文件
git add .

# 提交
git commit -m "Add Flask app with GitHub Actions automation"

# 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 推送代码
git push -u origin main
```

### 第2步：配置GitHub Actions权限

1. 访问你的GitHub仓库
2. 点击 **Settings** ⚙️
3. 点击 **Actions** （左侧菜单）
4. 点击 **General** （子菜单）
5. 向下滚动到 **Workflow permissions**
6. 选择 **✅ Read and write permissions**
7. 点击 **Save** 💾

### 第3步：测试工作流

**自动触发**：
```bash
# 修改data目录中的文件
echo "O1006,C002,200,EUR" >> data/order.txt

# 提交并推送
git add data/
git commit -m "Test: Update order data"
git push
```

**或手动触发**：
1. 访问仓库 → 点击 **Actions** 标签
2. 选择 **Update Database** 工作流
3. 点击 **Run workflow** → **Run workflow**

---

## 🎯 工作流执行内容

当工作流运行时，它会：

1. ✅ 检出代码
2. ✅ 设置Python 3.12环境
3. ✅ 安装依赖：`pip install pandas flask`
4. ✅ 运行 `clean_and_merge.py`
5. ✅ 生成/更新 `merged_data.db`
6. ✅ 提交并推送数据库文件到仓库

---

## 📊 数据流程图

```
┌─────────────┐
│  data/      │ ← 你在这里修改数据文件
│  order.txt  │
│  customer.txt│
└──────┬──────┘
       │ push
       ↓
┌──────────────────────┐
│  GitHub Actions      │ ← 自动触发工作流
│  - Python 3.12       │
│  - pandas & flask    │
└──────┬───────────────┘
       │ 运行脚本
       ↓
┌──────────────────────┐
│  clean_and_merge.py  │ ← 数据处理
│  - 去重              │
│  - 货币转换          │
│  - 数据合并          │
└──────┬───────────────┘
       │
       ↓
┌──────────────────────┐
│  merged_data.db      │ ← 生成的数据库
│  - merged_orders     │
│  - summary_by_region │
└──────┬───────────────┘
       │ 自动提交
       ↓
┌──────────────────────┐
│  GitHub Repository   │ ← 更新后的仓库
│  - 包含最新数据库    │
└──────────────────────┘
```

---

## 🔍 验证工作流是否成功

1. 访问你的GitHub仓库
2. 点击 **Actions** 标签
3. 查看 **Update Database** 工作流状态
4. 点击运行查看详细日志

**成功标志**：
- ✅ 蓝色对勾标记
- 日志显示：`✅ 数据库文件已提交并推送`

---

## 📱 使用更新后的数据库

每次工作流成功运行后：

```bash
# 拉取最新代码（包含更新后的数据库）
git pull

# 启动Flask应用
python run_flask.py

# 访问 http://localhost:5000 查看最新数据
```

---

## ⚡ 常用命令

```bash
# 1. 查看工作流状态（GitHub网页）
# 访问：https://github.com/YOUR_USERNAME/YOUR_REPO/actions

# 2. 手动触发工作流（GitHub网页）
# Actions → Update Database → Run workflow

# 3. 查看最近的运行日志（GitHub网页）
# 点击具体运行 → 查看日志

# 4. 下载构建产物（数据库文件）
# Actions → 选择运行 → Artifacts → merged-database → 下载
```

---

## 🐛 遇到问题？

### 问题1：工作流不触发

```bash
# 确保修改的是data目录中的文件
git add data/
git commit -m "Update data"
git push
```

### 问题2：工作流运行失败

1. 访问 Actions → 点击失败运行
2. 查看错误日志
3. 常见原因：
   - Python依赖问题 → 检查requirements.txt
   - 数据文件格式错误 → 检查data/order.txt格式
   - 权限问题 → 检查Workflow permissions设置

### 问题3：数据库文件没有提交

检查：
1. Settings → Actions → Workflow permissions → Read and write permissions
2. .gitignore中是否忽略了merged_data.db（应该不被忽略）

---

## 📚 更多信息

- 📖 [完整使用指南](GITHUB_ACTIONS_GUIDE.md)
- 🎨 [Flask应用文档](README.md)
- 🛠️ [GitHub Actions官方文档](https://docs.github.com/en/actions)

---

## ✨ 高级技巧

### 定时执行

在工作流文件中添加定时任务：

```yaml
on:
  schedule:
    - cron: '0 8 * * *'  # 每天早上8点（UTC）自动运行
```

### 多分支支持

```yaml
on:
  push:
    branches:
      - main
      - develop
      - feature/*
```

### 并行运行多个任务

```yaml
jobs:
  update-database:
    # ...
  run-tests:
    # ...
  deploy:
    needs: [update-database, run-tests]
    # ...
```

---

**准备好了吗？开始第一步：推送到GitHub！** 🚀

如果遇到任何问题，查看 [详细指南](GITHUB_ACTIONS_GUIDE.md) 或查看Actions日志获取更多信息。
