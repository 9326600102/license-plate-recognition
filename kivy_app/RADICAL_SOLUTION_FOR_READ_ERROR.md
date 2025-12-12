# 解决"ValueError: read of closed file"的激进方案

## 问题分析

"ValueError: read of closed file"错误通常与buildozer的内部文件处理机制有关，特别是在：
- 处理缓存文件时
- 使用较新版本的buildozer（1.4.0+）
- 在GitHub Actions等CI环境中

## 激进解决方案

以下是一个更彻底的解决方案，包含：
1. 使用更旧但更稳定的buildozer版本
2. 完全重置构建环境
3. 添加更详细的调试信息
4. 使用不同的构建策略

## 全新的build-apk.yml配置

```yaml
name: Build Android APK (Stable)

on:
  workflow_dispatch:  # 仅手动触发，避免自动构建消耗资源

jobs:
  build:
    runs-on: ubuntu-20.04  # 使用更稳定的Ubuntu版本
    timeout-minutes: 120   # 增加超时时间

    steps:
    - uses: actions/checkout@v3  # 使用较稳定的checkout版本

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'  # 使用更稳定的Python版本
        cache: 'pip'           # 启用pip缓存

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip wheel setuptools
        pip install buildozer==1.2.0 cython==0.29.21  # 使用非常稳定的旧版本

    - name: Install system dependencies
      run: |
        sudo apt update
        sudo apt install -y --no-install-recommends git zip unzip openjdk-11-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtiff5-dev libfreetype6-dev liblcms2-dev libwebp-dev tcl8.6-dev tk8.6-dev python3-tk libharfbuzz-dev libfribidi-dev libxcb1-dev

    - name: FULL CLEAN - Remove ALL previous builds and caches
      run: |
        echo "Cleaning build environment..."
        cd kivy_app
        rm -rf .buildozer
        rm -rf bin
        rm -rf .gitignore
        rm -rf __pycache__
        rm -f *.log
        rm -f .buildozer-*  # 移除所有buildozer相关的隐藏文件
        mkdir -p bin
        echo "Clean completed!"

    - name: Show system information
      run: |
        echo "System Information:"
        uname -a
        python --version
        pip --version
        buildozer --version
        java --version
        ls -la kivy_app/

    - name: Build APK with STABLE configuration
      env:
        PYTHONUNBUFFERED: 1
        PYTHONIOENCODING: utf-8
        BUILDOZER_WARN_ON_ROOT: '0'  # 禁用root警告
        ANDROID_SDK_ROOT: '/tmp/android-sdk'  # 使用临时SDK路径
      run: |
        cd kivy_app
        echo "Starting build at $(date)"
        
        # 创建简化的buildozer.spec（仅包含必要配置）
        cat > buildozer.spec << 'EOF'
[app]
title = License Plate Recognition
package.name = licenseplaterecognition
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv
requirements = python3,kivy==2.0.0,opencv-python,numpy,pillow
orientation = landscape

[android]
android.permissions = CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 31
android.minapi = 21
android.ndk = 23.1.7779620
android.use_androidx = True
fullscreen = 0
EOF

        # 显示最终的buildozer配置
        echo "Buildozer configuration:"
        cat buildozer.spec

        # 执行构建，使用更详细的日志
        buildozer -vvvv android debug 2>&1 | tee -a build.log
        
        echo "Build finished at $(date) with exit code: $?"
        
        # 检查构建结果
        ls -la bin/ 2>/dev/null || echo "Bin directory not found"
        ls -la .buildozer/ 2>/dev/null || echo ".buildozer directory not found"

    - name: Upload build logs
      if: always()  # 无论构建是否成功都上传日志
      uses: actions/upload-artifact@v3
      with:
        name: build-logs
        path: kivy_app/*.log

    - name: Upload APK if successful
      if: success()  # 仅在构建成功时上传APK
      uses: actions/upload-artifact@v3
      with:
        name: license-plate-recognition-apk
        path: kivy_app/bin/*.apk
```

## 实施步骤

1. **登录GitHub**并进入您的项目仓库

2. **创建新的工作流文件**：
   - 导航到 `.github/workflows/` 文件夹
   - 点击 "Add file" → "Create new file"
   - 文件名：`build-apk-stable.yml`
   - 复制上面的完整内容
   - 点击 "Commit changes"

3. **手动触发构建**：
   - 进入 "Actions" 页面
   - 选择 "Build Android APK (Stable)"
   - 点击 "Run workflow"
   - 等待构建完成

## 预期结果

这个激进的解决方案应该能解决"read of closed file"错误，因为：
- 使用了非常稳定的旧版本组合（buildozer 1.2.0 + Python 3.9）
- 完全重置了构建环境
- 使用了简化的buildozer配置
- 添加了更详细的调试信息
- 使用了临时的Android SDK路径

如果这个解决方案有效，我们可以逐步优化配置，添加更多功能。