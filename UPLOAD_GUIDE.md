# 📤 GitHub 文件上传指南

## 🎯 核心文件（必须上传）

以下文件是**必须上传**的，才能实现GitHub Actions自动化：

```
✅ 必须上传的文件：
├── .github/
│   └── workflows/
│       └── update_database.yml        ← GitHub Actions工作流
├── data/
│   ├── order.txt                      ← 订单数据（触发点）
│   └── customer.txt                   ← 客户数据（触发点）
├── clean_and_merge.py                 ← 数据处理脚本
├── app.py                             ← Flask应用
├── run_flask.py                       ← 一键启动脚本
├── templates/
│   └── index.html                     ← 前端页面
└── requirements.txt                   ← Python依赖列表
```

---

## 📝 可选文件（建议上传）

```
📚 建议上传的文档：
├── README.md                          ← 项目说明
├── .gitignore                         ← Git配置
├── GITHUB_ACTIONS_GUIDE.md            ← 详细使用指南
└── QUICKSTART_GITHUB_ACTIONS.md       ← 快速入门
```

---

## 🚫 不需要上传的文件

```
❌ 不需要上传（自动忽略）：
├── __pycache__/                       ← Python缓存
├── *.pyc                              ← 编译文件
├── venv/                              ← 虚拟环境
├── .env                               ← 环境变量
├── merged_data.db                     ← 数据库（会自动生成）
├── START_FLASK.bat                     ← Windows批处理
└── test_python.py                     ← 测试脚本
```

---

## 📤 上传方法：3种方式

### 方法1：使用Git命令（推荐，最可靠）

#### 步骤1：初始化Git仓库

打开PowerShell或CMD，运行：

```bash
# 进入项目目录
cd c:/Users/Celina/CodeBuddy/20260331192150

# 初始化Git仓库
git init
```

#### 步骤2：添加文件到暂存区

```bash
# 添加所有文件
git add .
```

**或者** 只添加核心文件：

```bash
# 添加核心文件
git add .github/ data/ clean_and_merge.py app.py run_flask.py templates/ requirements.txt .gitignore README.md
```

#### 步骤3：提交更改

```bash
# 提交文件
git commit -m "Initial commit: Add Flask app with GitHub Actions"
```

#### 步骤4：连接到GitHub仓库

**首先在GitHub上创建仓库：**

1. 访问 https://github.com/new
2. 仓库名称：例如 `order-dashboard`
3. 设置为 **Public** 或 **Private**
4. **不要**勾选 "Initialize this repository with a README"
5. 点击 **Create repository**

**然后连接仓库：**

```bash
# 添加远程仓库（替换为你的用户名和仓库名）
git remote add origin https://github.com/你的用户名/order-dashboard.git

# 查看远程仓库
git remote -v
```

#### 步骤5：推送到GitHub

```bash
# 推送代码到main分支
git push -u origin main
```

**如果遇到错误，使用强制推送：**

```bash
git push -u origin main --force
```

---

### 方法2：使用GitHub网页界面（适合小文件）

#### 步骤1：创建GitHub仓库

1. 访问 https://github.com/new
2. 输入仓库名称
3. 点击 **Create repository**

#### 步骤2：创建 `.github/workflows/` 目录

1. 点击 **Add file** → **Create new file**
2. 在文件名输入框中输入：`.github/workflows/update_database.yml`
3. 粘贴工作流内容
4. 滚动到底部，点击 **Commit changes**

#### 步骤3：创建 `data/` 目录

1. 点击 **Add file** → **Create new file**
2. 输入文件名：`data/order.txt`
3. 粘贴内容
4. 点击 **Commit changes**
5. 重复此步骤创建 `data/customer.txt`

#### 步骤4：上传其他文件

1. 点击 **Add file** → **Upload files**
2. 拖放或选择文件上传
3. 点击 **Commit changes**

**重复此步骤上传所有核心文件。**

---

### 方法3：使用GitHub Desktop（图形界面）

#### 步骤1：安装GitHub Desktop

1. 下载：https://desktop.github.com/
2. 安装并登录GitHub账号

#### 步骤2：克隆/创建仓库

1. 点击 **File** → **New repository**
2. 选择本地路径：`c:/Users/Celina/CodeBuddy\20260331192150`
3. 填写仓库名称和描述
4. 点击 **Create repository**

#### 步骤3：提交文件

1. 在左侧面板查看所有文件
2. 选择要提交的文件（绿色✓）
3. 在底部输入提交信息："Initial commit"
4. 点击 **Commit to main**

#### 步骤4：推送到GitHub

1. 点击右上角的 **Publish repository**
2. 填写仓库名称
3. 选择 **Public** 或 **Private**
4. 点击 **Publish repository**

---

## 🔍 验证上传是否成功

### 在GitHub网页上检查

1. 访问你的GitHub仓库
2. 检查文件列表是否包含所有核心文件

**应该看到的文件：**
```
your-repo/
├── .github/
│   └── workflows/
│       └── update_database.yml
├── data/
│   ├── order.txt
│   └── customer.txt
├── clean_and_merge.py
├── app.py
├── run_flask.py
├── templates/
│   └── index.html
├── requirements.txt
├── .gitignore
└── README.md
```

### 检查GitHub Actions

1. 点击仓库页面的 **Actions** 标签
2. 应该看到 **Update Database** 工作流
3. 点击可以查看工作流配置

---

## ⚙️ 配置GitHub Actions权限（重要！）

上传文件后，必须配置权限：

1. 访问你的GitHub仓库
2. 点击 **Settings** ⚙️（右上角）
3. 左侧菜单点击 **Actions**
4. 点击 **General**
5. 向下滚动到 **Workflow permissions**
6. 选择 **✅ Read and write permissions**
7. 点击 **Save** 💾

**这一步必须完成，否则GitHub Actions无法提交数据库文件！**

---

## 🧪 测试GitHub Actions

### 方法1：自动触发（修改data文件夹）

```bash
# 添加新的订单数据
echo "O1006,C002,200,EUR" >> data/order.txt

# 提交并推送
git add data/
git commit -m "Add new order"
git push
```

### 方法2：手动触发

1. 访问GitHub仓库
2. 点击 **Actions** 标签
3. 选择 **Update Database** 工作流
4. 点击 **Run workflow**
5. 选择分支，点击 **Run workflow**

### 查看执行结果

1. Actions标签中查看工作流运行状态
2. 蓝色✓表示成功，红色✗表示失败
3. 点击运行查看详细日志

---

## 📊 完整的上传清单

### 第一次上传（初始化）

```bash
cd c:/Users/Celina/CodeBuddy/20260331192150

git init
git add .
git commit -m "Initial commit: Add Flask app with GitHub Actions"
git remote add origin https://github.com/你的用户名/order-dashboard.git
git push -u origin main
```

### 后续更新（修改数据后）

```bash
# 修改data文件夹中的文件后
git add data/
git commit -m "Update data files"
git push
```

### 更新代码

```bash
# 修改代码后
git add .
git commit -m "Update code"
git push
```

---

## 🐛 常见问题

### 问题1：推送时提示 "Refusing to update"

**解决**：强制推送
```bash
git push -u origin main --force
```

### 问题2：提示 "Authentication failed"

**解决**：
1. 设置GitHub Personal Access Token
2. 或使用SSH密钥
3. 在推送时输入用户名和密码（Token）

### 问题3：文件太大

**解决**：使用Git LFS
```bash
git lfs install
git lfs track "*.db"
git add .gitattributes
git commit -m "Add Git LFS"
```

### 问题4：.gitignore不生效

**解决**：已追踪的文件需要先移除
```bash
git rm --cached filename
git commit -m "Remove from tracking"
```

---

## 📞 需要帮助？

- 📚 [GitHub官方文档](https://docs.github.com/)
- 🎬 [GitHub视频教程](https://www.youtube.com/github)
- 💬 [GitHub Community Forum](https://github.community/)

---

## ✅ 完成检查清单

上传完成后，检查以下项目：

- [ ] 所有核心文件已上传
- [ ] GitHub Actions配置文件存在
- [ ] 数据文件在data/目录中
- [ ] Workflow permissions已设置为"Read and write permissions"
- [ ] 可以在Actions标签中看到工作流
- [ ] 测试触发工作流成功

---

**现在开始上传吧！按照上面的步骤，几分钟内就能完成。** 🚀
