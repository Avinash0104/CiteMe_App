# 推送到 GitLab 的步骤

## 问题
GitLab 要求使用 Personal Access Token 而不是密码进行认证。

## 解决方案

### 方法 1: 使用 Personal Access Token（推荐）

1. **在 GitLab 上创建 Personal Access Token**:
   - 登录 GitLab: https://projects.cs.nott.ac.uk
   - 点击右上角头像 → **Settings** → **Access Tokens**
   - 或者直接访问: https://projects.cs.nott.ac.uk/-/profile/personal_access_tokens
   - 填写信息：
     - **Token name**: `CiteMe-Project-Token`
     - **Expiration date**: 选择过期日期（或留空）
     - **Scopes**: 勾选 `write_repository` 和 `read_repository`
   - 点击 **Create personal access token**
   - **重要**: 复制生成的 token（只显示一次！）

2. **使用 Token 推送代码**:
   ```bash
   cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project
   
   # 使用 token 作为密码（用户名是你的邮箱）
   git remote set-url origin https://scyyl38%40nottingham.ac.uk@projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project.git
   
   # 推送时，用户名输入: scyyl38@nottingham.ac.uk
   # 密码输入: 你刚才复制的 token
   git push -u origin main
   ```

### 方法 2: 使用 SSH（更安全，推荐长期使用）

1. **生成 SSH 密钥**（如果还没有）:
   ```bash
   ssh-keygen -t ed25519 -C "scyyl38@nottingham.ac.uk"
   # 按回车使用默认路径
   # 可以设置密码或直接回车
   ```

2. **复制公钥**:
   ```bash
   cat ~/.ssh/id_ed25519.pub
   # 复制输出的内容
   ```

3. **在 GitLab 上添加 SSH 密钥**:
   - 登录 GitLab: https://projects.cs.nott.ac.uk
   - 点击右上角头像 → **Settings** → **SSH Keys**
   - 或者直接访问: https://projects.cs.nott.ac.uk/-/profile/keys
   - 粘贴刚才复制的公钥
   - 点击 **Add key**

4. **使用 SSH URL 推送**:
   ```bash
   cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project
   
   # 使用 SSH URL
   git remote set-url origin git@projects.cs.nott.ac.uk:comp2002/2025-2026/team38_project.git
   
   # 推送（不需要输入密码）
   git push -u origin main
   ```

### 方法 3: 使用 Git Credential Helper（临时方案）

如果你想暂时使用密码，可以配置 Git 凭据助手：

```bash
# 配置 Git 凭据助手（macOS）
git config --global credential.helper osxkeychain

# 然后推送，第一次会提示输入用户名和密码
git push -u origin main
```

## 当前状态

你的代码已经：
- ✅ 初始化了 Git 仓库
- ✅ 添加了所有文件
- ✅ 创建了初始提交
- ✅ 配置了远程仓库

只需要完成认证即可推送。

## 快速命令（使用 Token）

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 确保远程仓库配置正确
git remote -v

# 推送（会提示输入用户名和 token）
git push -u origin main
# 用户名: scyyl38@nottingham.ac.uk
# 密码: 你的 Personal Access Token
```

## 验证推送结果

推送成功后：
1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 你应该能看到所有文件已经上传
3. 检查提交历史，应该能看到 "Initial commit: CiteMe Project structure"


