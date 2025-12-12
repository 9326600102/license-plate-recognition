# GitHub添加Patched工作流文件详细步骤指南

## 📋 准备工作
- 确保您已经登录GitHub账号
- 您的仓库地址：`https://github.com/932660012/qpsb`
- 本地已有的工作流文件：`c:\Users\86183\Documents\trae_projects\app\kivy_app\build-apk-patched.yml`

## 🚀 方法一：通过GitHub网页界面添加（推荐）

### 步骤1：进入仓库页面
1. 打开浏览器，访问：`https://github.com/932660012/qpsb`
2. 确认您已登录GitHub账号

### 步骤2：进入Actions页面
1. 点击仓库顶部导航栏中的 **Actions** 选项卡
   ![Actions选项卡位置](https://user-images.githubusercontent.com/XXXX/XXXX/action-tab.png)

### 步骤3：创建新工作流
1. 点击页面左侧的 **New workflow** 按钮
   ![New workflow按钮](https://user-images.githubusercontent.com/XXXX/XXXX/new-workflow.png)

### 步骤4：选择手动创建
1. 在「Choose a workflow」页面，滚动到底部
2. 点击 **Set up a workflow yourself** 链接
   ![Set up a workflow yourself](https://user-images.githubusercontent.com/XXXX/XXXX/set-up-yourself.png)

### 步骤5：配置工作流文件
1. **设置文件名**：
   - 在编辑器页面的顶部，找到文件名输入框
   - 将默认的 `main.yml` 改为 `build-apk-patched.yml`
   
2. **清空默认内容**：
   - 全选编辑器中的默认文本（Ctrl+A）
   - 删除所有内容

3. **复制本地文件内容**：
   - 打开本地文件：`c:\Users\86183\Documents\trae_projects\app\kivy_app\build-apk-patched.yml`
   - 可以使用记事本、VS Code或其他文本编辑器打开
   - 全选文件内容（Ctrl+A）
   - 复制内容（Ctrl+C）

4. **粘贴到GitHub编辑器**：
   - 将复制的内容粘贴到GitHub的编辑器中（Ctrl+V）
   - 确认内容完整且格式正确

### 步骤6：提交工作流文件
1. **设置提交信息**：
   - 在页面底部的「Commit new file」部分
   - 在「Add file via upload」下方的输入框中，填写提交信息
   - 建议填写：`Add patched Android build workflow to fix 'read of closed file' error`

2. **选择提交方式**：
   - 选择「Commit directly to the main branch」（直接提交到主分支）

3. **完成提交**：
   - 点击 **Commit new file** 按钮
   - 等待页面刷新，确认文件已创建

## 📁 方法二：通过本地仓库推送（适合熟悉Git的用户）

### 步骤1：打开命令行工具
- 在Windows上，打开PowerShell或命令提示符

### 步骤2：导航到本地仓库目录
```powershell
cd c:\Users\86183\Documents\trae_projects\app
```

### 步骤3：创建GitHub工作流目录
```powershell
mkdir -p .github/workflows
```

### 步骤4：复制工作流文件
```powershell
Copy-Item kivy_app\build-apk-patched.yml -Destination .github/workflows/
```

### 步骤5：提交更改
```powershell
git add .github/workflows/build-apk-patched.yml
git commit -m "Add patched Android build workflow"
git push origin main
```

## 🔍 验证工作流文件

### 验证方法1：在GitHub上查看
1. 进入仓库的Actions页面：`https://github.com/932660012/qpsb/actions`
2. 在左侧「Workflows」列表中，应该能看到「Build Android APK (Patched)」
3. 点击该工作流，确认文件已正确添加

### 验证方法2：检查文件路径
- 工作流文件应该位于：`https://github.com/932660012/qpsb/blob/main/.github/workflows/build-apk-patched.yml`
- 访问该链接，确认文件内容正确

## 🚀 触发构建

1. 进入「Build Android APK (Patched)」工作流页面
2. 点击右上角的 **Run workflow** 按钮
3. 在弹出的窗口中，再次点击 **Run workflow** 按钮
4. 等待构建开始，查看实时日志

## 📋 build-apk-patched.yml文件说明

这个工作流文件包含了以下关键修复：
- 使用Python 3.8版本，避免Python 3.10+的兼容性问题
- 使用buildozer 1.4.0和cython 0.29.32版本
- 添加了对buildozer download函数的补丁，解决"read of closed file"错误
- 包含完整的系统依赖安装和APK构建步骤

## ❓ 常见问题解答

### 问题1：找不到「New workflow」按钮？
- 请确认您有仓库的写入权限
- 检查仓库是否已禁用Actions功能

### 问题2：文件上传失败？
- 检查网络连接
- 确认文件大小不超过GitHub的限制
- 尝试分步骤复制粘贴内容

### 问题3：构建失败？
- 查看构建日志，找出具体错误信息
- 检查buildozer.spec配置是否正确
- 确认所需依赖都已正确添加

## 🎯 完成后操作

1. 等待构建完成（约30-60分钟）
2. 从构建结果的Artifacts中下载APK文件
3. 传输到Android设备并安装测试
4. 如遇到问题，查看构建日志或参考`FINAL_EXECUTION_GUIDE.md`

祝您构建成功！