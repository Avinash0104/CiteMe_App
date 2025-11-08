# 初始化 GitLab 项目 - 步骤说明

## 当前问题
错误信息：`A default branch (e.g. main) does not yet exist for comp2002/2025-2026/team38_project`

这说明项目是空的，需要先在 GitLab 网页上初始化。

## 解决方案：在 GitLab 网页上初始化项目

### 步骤 1: 访问项目页面
1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 你应该能看到 "This project is empty" 的提示

### 步骤 2: 初始化项目
有两种方式：

**方式 A: 使用 README 初始化（推荐）**
1. 点击 **"Initialize repository with a README"** 按钮
2. 这会创建一个 README.md 文件并创建默认分支（main 或 master）
3. 项目初始化完成后，再推送代码

**方式 B: 创建第一个文件**
1. 点击 **"Create file"** 按钮
2. 创建一个简单的文件（如 `README.md`）
3. 输入内容：
   ```
   # CiteMe Project
   
   This is the initial commit.
   ```
4. 在 "Commit message" 输入: `Initial commit`
5. 选择分支: `main`（如果可用）或 `master`
6. 点击 **"Commit changes"** 按钮

**方式 C: 上传文件**
1. 点击 **"Upload file"** 按钮
2. 上传一个文件（如 `README.md`）
3. 提交更改

### 步骤 3: 初始化后推送代码
项目初始化后，在终端执行：

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 先拉取远程的初始提交（如果有）
git pull origin main --allow-unrelated-histories

# 或者如果远程是 master 分支
# git pull origin master --allow-unrelated-histories

# 然后推送
git push -u origin main
```

如果远程分支是 `master`，使用：
```bash
git pull origin master --allow-unrelated-histories
git push -u origin master
```

## 快速操作步骤

1. ✅ 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. ✅ 点击 **"Initialize repository with a README"**
3. ✅ 等待项目初始化完成
4. ✅ 回到终端执行推送命令

## 推送命令（初始化后）

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 拉取远程初始提交并合并
git pull origin main --allow-unrelated-histories

# 如果有冲突，解决冲突后：
git add .
git commit -m "Merge remote initial commit"

# 推送代码
git push -u origin main
```

## 如果远程分支是 master

如果 GitLab 使用 `master` 作为默认分支：

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 切换到 master 分支
git branch -M master

# 拉取远程初始提交
git pull origin master --allow-unrelated-histories

# 推送代码
git push -u origin master
```

## 验证推送结果

推送成功后：
1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 你应该能看到所有文件已经上传
3. 检查提交历史，应该能看到：
   - `Initial commit`（GitLab 创建的）
   - `Initial commit: CiteMe Project structure`（你的提交）
   - `Add GitLab push instructions`（你的提交）

