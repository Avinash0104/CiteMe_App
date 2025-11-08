# 如何在 GitLab 上创建 Personal Access Token

## 方法 1: 通过网页界面创建（推荐）

### 步骤 1: 登录 GitLab
1. 访问: https://projects.cs.nott.ac.uk
2. 使用你的账号登录:
   - **Username/Email**: `scyyl38@nottingham.ac.uk`
   - **Password**: `Lyh67897989`

### 步骤 2: 进入 Access Tokens 页面
有两种方式：

**方式 A: 通过用户设置**
1. 点击右上角的**头像**（或你的用户名）
2. 在下拉菜单中选择 **Settings**（设置）
3. 在左侧菜单中找到 **Access Tokens**（访问令牌）
4. 点击进入

**方式 B: 直接访问链接**
直接访问: https://projects.cs.nott.ac.uk/-/profile/personal_access_tokens

### 步骤 3: 创建新的 Token
1. 在 "Add new token" 部分填写信息：
   - **Token name**（令牌名称）: `CiteMe-Project-Token`
   - **Expiration date**（过期日期）: 
     - 可以选择一个未来的日期（如 2025-12-31）
     - 或者留空（永不过期，不推荐用于生产环境）
   - **Select scopes**（选择权限范围）: 勾选以下选项：
     - ✅ **`read_repository`** - 读取仓库内容
     - ✅ **`write_repository`** - 写入仓库内容（推送代码）
     - ✅ **`api`** - 访问 API（可选，如果需要）

2. 点击 **Create personal access token**（创建个人访问令牌）按钮

### 步骤 4: 复制 Token
1. **重要**: Token 只会显示一次！
2. 立即复制生成的 token（一串很长的字符，类似：`glpat-xxxxxxxxxxxxxxxxxxxx`）
3. 保存到安全的地方（密码管理器或临时文件）
4. 如果关闭页面，将无法再次查看 token

## 方法 2: 通过项目设置创建（项目级别 Token）

如果你需要项目级别的 token：

1. 进入你的项目: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 点击左侧菜单 **Settings** → **Access Tokens**
3. 填写信息并创建（步骤类似）

## 使用 Token 推送代码

创建 token 后，在终端执行：

```bash
cd /Users/Zhuanz/Desktop/code/Lean/CiteMe-Project

# 推送代码
git push -u origin main
```

当提示输入凭据时：
- **Username**: `scyyl38@nottingham.ac.uk`
- **Password**: 粘贴你刚才复制的 **Personal Access Token**（不是你的登录密码！）

## 安全提示

1. **不要分享你的 Token**: Token 就像密码一样，不要分享给他人
2. **定期更换**: 建议定期更换 token，特别是如果怀疑泄露
3. **最小权限原则**: 只勾选你需要的权限（`read_repository` 和 `write_repository`）
4. **设置过期日期**: 为 token 设置合理的过期日期
5. **撤销 Token**: 如果不再需要，可以在 Access Tokens 页面撤销它

## 如果忘记或丢失 Token

如果忘记或丢失 token：
1. 回到 Access Tokens 页面
2. 找到对应的 token
3. 点击 **Revoke**（撤销）删除旧 token
4. 创建新的 token

## 常见问题

### Q: Token 和密码有什么区别？
A: Token 是专门用于 API 和 Git 操作的凭证，比密码更安全，可以设置过期时间和权限范围。

### Q: 为什么不能直接用密码？
A: 现代 GitLab 为了安全，要求使用 Personal Access Token 或 SSH 密钥进行 Git 操作。

### Q: Token 过期了怎么办？
A: 创建新的 token，然后更新 Git 凭据或重新推送。

### Q: 可以在多个项目使用同一个 Token 吗？
A: 可以，Personal Access Token 是用户级别的，可以在所有你有权限的项目中使用。

## 下一步

创建 token 后，告诉我，我可以帮你推送代码到 GitLab！


