# 如何推送代码到 GitLab - 完整指南

## 前提条件检查

在推送之前，请确保：

1. ✅ Git 仓库已初始化（已完成）
2. ✅ 所有文件已添加（已完成）
3. ✅ 已创建提交（已完成）
4. ✅ 远程仓库已配置（已完成）
5. ⚠️ Token 有正确的权限（需要检查）
6. ⚠️ 项目已初始化（需要检查）

## 方法 1: 使用 Personal Access Token 推送（推荐）

### 步骤 1: 确保 Token 有正确权限

1. 访问: https://projects.cs.nott.ac.uk/-/profile/personal_access_tokens
2. 检查你的 token 权限，确保勾选了：
   - ✅ **`read_repository`** - 读取仓库
   - ✅ **`write_repository`** - 写入仓库（推送代码）

3. 如果权限不足：
   - 撤销旧 token
   - 创建新 token，**必须勾选** `read_repository` 和 `write_repository`
   - 复制新 token

### 步骤 2: 在终端执行推送命令

```bash
# 进入项目目录
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 使用你的 token 配置远程仓库
git remote set-url origin https://scyyl38%40nottingham.ac.uk:你的TOKEN@projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project.git

# 推送代码
git push -u origin main
```

**注意**: 将 `你的TOKEN` 替换为你的实际 token。

### 步骤 3: 如果提示输入凭据

如果命令提示输入用户名和密码：
- **Username**: `scyyl38@nottingham.ac.uk`
- **Password**: 粘贴你的 **Personal Access Token**（不是登录密码）

---

## 方法 2: 如果推送失败，检查项目状态

### 步骤 1: 检查项目是否为空

1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 如果显示 "This project is empty"：
   - 点击 **"Initialize repository with a README"** 按钮
   - 或者点击 **"Upload file"** 上传一个文件
   - 或者点击 **"Create file"** 创建一个文件

### 步骤 2: 初始化后重新推送

项目初始化后，再次执行推送命令：

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project
git push -u origin main
```

---

## 方法 3: 使用 GitLab Web IDE（如果推送一直失败）

如果推送一直失败，可以使用 GitLab Web IDE：

### 步骤 1: 打开 Web IDE

1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 点击 **Web IDE** 按钮（或按键盘上的 `.` 键）
3. 等待 Web IDE 加载

### 步骤 2: 在 Web IDE 中上传文件

1. 在 Web IDE 中，点击左侧的 **"Upload"** 按钮
2. 选择你的项目文件，或者：
   - 创建文件夹结构
   - 创建文件并粘贴内容
   - 提交更改

### 步骤 3: 提交更改

1. 在 Web IDE 中，点击左侧的 **"Source Control"** 图标
2. 输入提交信息: `Initial commit: CiteMe Project structure`
3. 点击 **"Commit"** 按钮
4. 点击 **"Push"** 按钮推送到远程仓库

---

## 方法 4: 使用 SSH（长期推荐）

如果经常需要推送，建议使用 SSH：

### 步骤 1: 生成 SSH 密钥（如果还没有）

```bash
# 生成 SSH 密钥
ssh-keygen -t ed25519 -C "scyyl38@nottingham.ac.uk"

# 按回车使用默认路径
# 可以设置密码或直接回车
```

### 步骤 2: 复制公钥

```bash
# 显示公钥内容
cat ~/.ssh/id_ed25519.pub

# 复制输出的内容
```

### 步骤 3: 在 GitLab 上添加 SSH 密钥

1. 访问: https://projects.cs.nott.ac.uk/-/profile/keys
2. 点击 **"Add new key"**
3. 粘贴刚才复制的公钥
4. 点击 **"Add key"**

### 步骤 4: 使用 SSH URL 推送

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 使用 SSH URL
git remote set-url origin git@projects.cs.nott.ac.uk:comp2002/2025-2026/team38_project.git

# 推送（不需要输入密码）
git push -u origin main
```

---

## 快速推送命令（使用 Token）

如果你有正确的 token，直接执行：

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 替换 YOUR_TOKEN 为你的实际 token
git remote set-url origin https://scyyl38%40nottingham.ac.uk:YOUR_TOKEN@projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project.git

# 推送
git push -u origin main
```

---

## 常见问题解决

### 问题 1: 403 错误 - 权限不足

**解决方案**:
- 检查 Token 权限，确保有 `read_repository` 和 `write_repository`
- 创建新 token 并重新推送

### 问题 2: 项目为空

**解决方案**:
- 在 GitLab 网页上初始化项目
- 然后再推送

### 问题 3: 分支被保护

**解决方案**:
- 访问项目 → Settings → Repository → Protected branches
- 临时取消保护或调整规则

### 问题 4: 认证失败

**解决方案**:
- 使用 Personal Access Token 而不是密码
- 或者使用 SSH 密钥

---

## 验证推送结果

推送成功后：

1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 你应该能看到所有文件已经上传
3. 检查提交历史，应该能看到：
   - `Initial commit: CiteMe Project structure`
   - `Add GitLab push instructions`

---

## 当前本地状态

你的本地代码已经准备好了：
- ✅ Git 仓库已初始化
- ✅ 所有文件已添加（30 个文件）
- ✅ 已创建 2 个提交
- ✅ 远程仓库已配置

只需要解决权限问题，就可以推送了！

