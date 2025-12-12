# GitHub添加工作流文件详细步骤

根据您提供的GitHub仓库截图，以下是**详细的步骤**来添加build-apk-final.yml文件：

## 📌 前提条件
您已经登录GitHub，并且在仓库页面：https://github.com/932660012/qpsb

## 🚀 详细步骤

### 步骤1：进入工作流目录
1. 在仓库页面，点击上方的**Code**标签
2. 在左侧文件列表中，找到并点击 `.github/workflows/` 文件夹（如果没有，需要先创建）

### 步骤2：创建新文件
1. 在 `.github/workflows/` 目录页面，点击右上角的 **Add file** 按钮
2. 从下拉菜单中选择 **Create new file**

### 步骤3：设置文件名
在页面顶部的文件名输入框中，输入：
```
build-apk-final.yml
```

### 步骤4：复制文件内容
1. 打开本地的 `build-apk-final.yml` 文件
2. 复制**全部内容**（Ctrl+A 然后 Ctrl+C）
3. 回到GitHub页面，在代码编辑区域粘贴内容（Ctrl+V）

### 步骤5：提交更改
1. 滚动到页面底部
2. 在**Commit new file**部分：
   - 在 **Add a commit message** 输入框中输入：`Add final solution for read of closed file error`
   - 选择 **Commit directly to the main branch**
   - 点击绿色的 **Commit new file** 按钮

## 📁 本地文件内容（供复制）

```yaml
name: Build Android APK (Final Solution)

on:
  workflow_dispatch:  # 仅手动触发

jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 120

    steps:
    - uses: actions/checkout@v3

    - name: 使用预配置的Android构建环境
      uses: docker://kivy/buildozer:stable
      with:
        args: |
          bash -c "cd /github/workspace/kivy_app && \
                  rm -rf .buildozer bin && \
                  mkdir -p bin && \
                  echo '[app]\ntitle = License Plate Recognition\npackage.name = licenseplaterecognition\npackage.domain = org.example\nsource.dir = .\nsource.include_exts = py,png,jpg,kv\nrequirements = python3,kivy==2.0.0,opencv-python,numpy,pillow\norientation = landscape\n\n[android]\nandroid.permissions = CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE\nandroid.api = 31\nandroid.minapi = 21\nandroid.ndk = 23.1.7779620\nandroid.use_androidx = True\nfullscreen = 0' > buildozer.spec && \
                  buildozer android debug"

    - name: 上传APK
      uses: actions/upload-artifact@v3
      with:
        name: license-plate-recognition-apk
        path: kivy_app/bin/*.apk

    - name: 上传日志
      if: always()
      uses: actions/upload-artifact@v3
      with:
        name: build-logs
        path: kivy_app/*.log
```

## ✅ 完成后操作

1. 进入GitHub仓库的 **Actions** 标签页
2. 在左侧工作流列表中找到 **Build Android APK (Final Solution)**
3. 点击右侧的 **Run workflow** 按钮
4. 在弹出的对话框中，点击绿色的 **Run workflow** 按钮开始构建
5. 等待构建完成（约1-2小时）
6. 构建成功后，在构建结果页面的 **Artifacts** 部分下载APK文件

## 🆘 如果遇到问题

- 如果没有 `.github/workflows/` 文件夹：
  1. 点击 **Add file** → **Create new file**
  2. 在文件名输入框中输入 `.github/workflows/build-apk-final.yml`
  3. GitHub会自动创建所需的目录结构

- 如果无法粘贴内容：
  1. 确保您复制了完整的YAML内容
  2. 尝试使用鼠标右键粘贴而不是快捷键

## 📞 联系支持
如果仍然遇到问题，可以在GitHub仓库中创建Issue，或者联系仓库管理员获取帮助。