# 推送问题排查指南

## 当前问题
错误信息：`You are not allowed to push code to this project` (403)

## 可能的原因和解决方案

### 1. Token 权限不足

**问题**: Token 创建时可能没有勾选 `write_repository` 权限

**解决方案**:
1. 访问: https://projects.cs.nott.ac.uk/-/profile/personal_access_tokens
2. 检查你的 token 权限
3. 如果权限不足，需要：
   - 撤销旧 token
   - 创建新 token，确保勾选：
     - ✅ `read_repository`
     - ✅ `write_repository`
     - ✅ `api` (可选)

### 2. 项目是空的，需要先初始化

**问题**: GitLab 项目可能是空的，需要先在网页上初始化

**解决方案**:
1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 检查项目是否为空
3. 如果项目是空的：
   - 在 GitLab 网页上点击 "Initialize repository with a README"
   - 或者先创建一个文件
   - 然后再推送

### 3. 分支保护规则

**问题**: 项目可能设置了分支保护，不允许直接推送

**解决方案**:
1. 访问项目 → Settings → Repository
2. 展开 "Protected branches"
3. 检查 `main` 或 `master` 分支是否被保护
4. 如果是，需要：
   - 临时取消保护
   - 或者使用 Merge Request 方式

### 4. 项目权限设置

**问题**: 你的账号可能没有项目的写入权限

**解决方案**:
1. 检查你是否是项目的 Owner 或 Maintainer
2. 如果不是，联系项目管理员添加权限
3. 或者使用项目级别的 Deploy Token

### 5. 使用 Deploy Token（替代方案）

如果 Personal Access Token 不行，可以尝试 Deploy Token：

1. 访问项目 → Settings → Repository
2. 展开 "Deploy tokens"
3. 创建新的 Deploy Token：
   - Name: `CiteMe-Project-Deploy`
   - Scopes: 勾选 `read_repository` 和 `write_repository`
4. 使用 Deploy Token 的用户名和密码推送

## 推荐的解决步骤

### 步骤 1: 检查 Token 权限
1. 访问: https://projects.cs.nott.ac.uk/-/profile/personal_access_tokens
2. 找到你的 token
3. 检查权限是否包含 `write_repository`
4. 如果没有，创建新 token

### 步骤 2: 检查项目状态
1. 访问: https://projects.cs.nott.ac.uk/comp2002/2025-2026/team38_project
2. 检查项目是否为空
3. 如果为空，先初始化

### 步骤 3: 检查分支保护
1. 访问项目 → Settings → Repository → Protected branches
2. 检查是否有保护规则
3. 如果有，临时取消或调整

### 步骤 4: 重新推送
使用新 token 或调整后的设置重新推送

## 快速检查清单

- [ ] Token 有 `write_repository` 权限
- [ ] Token 有 `read_repository` 权限
- [ ] 项目不是空的（或已初始化）
- [ ] 分支没有被保护（或已调整）
- [ ] 账号有项目写入权限
- [ ] Token 没有过期

## 如果以上都不行

可以尝试：
1. 在 GitLab 网页上直接上传文件
2. 使用 GitLab Web IDE
3. 联系项目管理员检查权限设置


