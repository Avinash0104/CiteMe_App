# GitLab 仓库设置指南

本指南将帮助你将 CiteMe-Project 作为初始版本推送到 GitLab。

## 步骤 1: 在 GitLab 上创建新项目

1. 登录你的 GitLab 账户
2. 点击右上角的 "+" 按钮，选择 "New project/repository"
3. 选择 "Create blank project"
4. 填写项目信息：
   - **Project name**: `CiteMe-Project`
   - **Project slug**: `citeme-project` (会自动生成)
   - **Visibility Level**: 选择 Private 或 Public
   - **不要**勾选 "Initialize repository with a README"（因为我们已经有了）
5. 点击 "Create project"

## 步骤 2: 在本地初始化 Git 仓库

在项目根目录下执行以下命令：

```bash
# 进入项目目录
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 初始化 Git 仓库
git init

# 配置 Git 用户信息（如果还没配置过）
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

## 步骤 3: 添加所有文件到 Git

```bash
# 添加所有文件到暂存区
git add .

# 检查将要提交的文件
git status
```

## 步骤 4: 创建初始提交

```bash
# 创建初始提交
git commit -m "Initial commit: CiteMe Project structure

- Add backend FastAPI application structure
- Add frontend React/Tailwind setup
- Add project documentation
- Add CI/CD configuration"
```

## 步骤 5: 连接到 GitLab 远程仓库

从 GitLab 项目页面复制仓库 URL（HTTPS 或 SSH），然后执行：

```bash
# 添加远程仓库（使用 HTTPS）
git remote add origin https://gitlab.com/your-username/citeme-project.git

# 或者使用 SSH（推荐）
# git remote add origin git@gitlab.com:your-username/citeme-project.git

# 验证远程仓库配置
git remote -v
```

**注意**: 将 `your-username` 替换为你的 GitLab 用户名。

## 步骤 6: 推送代码到 GitLab

```bash
# 设置默认分支为 main（如果 GitLab 使用 main）
git branch -M main

# 推送代码到 GitLab
git push -u origin main
```

如果 GitLab 使用 `master` 作为默认分支：

```bash
# 设置默认分支为 master
git branch -M master

# 推送代码到 GitLab
git push -u origin master
```

## 步骤 7: 验证推送结果

1. 刷新 GitLab 项目页面
2. 你应该能看到所有文件已经上传
3. 检查 `.gitignore` 是否正确排除了不需要的文件

## 常见问题

### 问题 1: 推送时要求输入用户名和密码

**解决方案**: 使用 SSH 密钥或 Personal Access Token

**使用 SSH**:
1. 生成 SSH 密钥（如果还没有）:
   ```bash
   ssh-keygen -t ed25519 -C "your.email@example.com"
   ```
2. 将公钥添加到 GitLab: Settings → SSH Keys
3. 使用 SSH URL 作为远程仓库地址

**使用 Personal Access Token**:
1. GitLab → Settings → Access Tokens
2. 创建具有 `write_repository` 权限的 token
3. 推送时使用 token 作为密码

### 问题 2: 分支名称不匹配

如果 GitLab 默认分支是 `master` 而本地是 `main`（或反之），执行：

```bash
# 重命名本地分支
git branch -M main  # 或 master

# 推送并设置上游
git push -u origin main  # 或 master
```

### 问题 3: 需要更新 .gitignore

如果发现某些文件不应该被提交，编辑 `.gitignore` 后：

```bash
# 从 Git 中移除已跟踪的文件（但保留本地文件）
git rm --cached <file>

# 重新提交
git add .gitignore
git commit -m "Update .gitignore"
git push
```

## 后续操作

### 设置 GitLab CI/CD

项目已包含 `.gitlab-ci.yml` 配置文件。在 GitLab 中：
1. 进入项目 → Settings → CI/CD
2. 展开 "Variables"
3. 添加必要的环境变量（如 API keys）

### 保护主分支

1. 进入项目 → Settings → Repository
2. 展开 "Protected branches"
3. 保护 `main` 或 `master` 分支，防止直接推送

### 添加协作者

1. 进入项目 → Settings → Members
2. 添加团队成员并分配角色

## 快速命令总结

```bash
# 完整流程（一次性执行）
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project
git init
git add .
git commit -m "Initial commit: CiteMe Project structure"
git remote add origin https://gitlab.com/your-username/citeme-project.git
git branch -M main
git push -u origin main
```

**记住**: 将 `your-username` 替换为你的实际 GitLab 用户名！


