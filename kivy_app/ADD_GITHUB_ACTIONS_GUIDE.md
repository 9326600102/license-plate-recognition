# 添加GitHub Actions构建配置指南

## 步骤1：回到仓库代码页面

1. 点击页面顶部导航栏中的 **"Code"** 选项卡（不是"文件"）
2. 这会带您回到仓库的代码文件列表页面

## 步骤2：检查是否存在.github/workflows目录

1. 在代码文件列表中，查找是否有 **`.github`** 目录（注意是隐藏目录，以点开头）
2. 如果有，点击进入查看是否包含 `workflows` 子目录
3. 如果 `workflows` 目录中已有 `build-apk.yml` 文件，则无需创建

## 步骤3：手动创建构建配置文件

如果缺少 `.github/workflows/build-apk.yml` 文件，请按照以下步骤创建：

### 方法1：通过GitHub网页界面创建

1. 在代码文件列表页面，点击 **"Add file"** 按钮
2. 选择 **"Create new file"** 选项
3. 在文件名输入框中，直接输入完整路径：
   ```
   .github/workflows/build-apk.yml
   ```
   （GitHub会自动创建所需的目录结构）

4. 复制以下内容到文件编辑区域：

```yaml
name: Build Android APK

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v3
      with:
        python-version: '3.10'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install buildozer cython==0.29.32

    - name: Build APK
      run: |
        cd kivy_app
        buildozer -v android debug

    - name: Upload APK
      uses: actions/upload-artifact@v3
      with:
        name: app-debug
        path: kivy_app/bin/*.apk
```

5. 向下滚动到页面底部
6. 在 **"Commit new file"** 部分，输入提交信息（如 "Add GitHub Actions build configuration"）
7. 选择 **"Commit directly to the main branch"**
8. 点击 **"Commit new file"** 按钮

### 方法2：从本地上传

1. 确保您的本地项目中已包含 `.github/workflows/build-apk.yml` 文件
2. 通过GitHub网页界面上传整个项目文件夹

## 步骤4：触发自动构建

1. 文件创建成功后，点击页面顶部导航栏中的 **"Actions"** 选项卡
2. 您应该能看到一个名为 "Build Android APK" 的工作流
3. 如果工作流没有自动开始，点击 **"Run workflow"** 按钮手动触发

## 步骤5：下载构建好的APK

1. 构建完成后（状态变为绿色的 "Success"），点击该工作流
2. 向下滚动到 **"Artifacts"** 部分
3. 点击 "app-debug" 下载包含APK的压缩包
4. 解压后即可得到可安装的APK文件

## 常见问题

如果构建失败，请查看日志了解具体错误信息。常见问题包括：
- Python依赖安装失败
- Buildozer配置错误
- 构建环境问题

您可以根据日志中的错误信息进行相应的调整。