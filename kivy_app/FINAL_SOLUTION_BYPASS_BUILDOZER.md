# 终极解决方案：绕过buildozer的download函数错误

## 问题根源
错误发生在buildozer的`download`函数中调用`urlretrieve`时，临时文件被意外关闭：
```
File "/opt/hostedtoolcache/Python/3.10.19/x64/lib/python3.10/urllib/request.py", line 1848, in retrieve
  block = fp.read(bs)
ValueError: read of closed file
```

这是**buildozer与Python 3.10+ urllib库的兼容性bug**，无法通过简单的版本降级解决。

## 终极解决方案：使用预构建环境

### 方案1：使用GitHub Actions的预构建Android镜像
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

### 方案2：手动下载依赖，完全避开buildozer download
```yaml
name: Build Android APK (Manual Download)

on:
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-20.04
    timeout-minutes: 120

    steps:
    - uses: actions/checkout@v3

    - name: 设置Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.8'  # 使用更旧的Python版本

    - name: 安装系统依赖
      run: |
        sudo apt update
        sudo apt install -y git zip unzip openjdk-8-jdk ant

    - name: 手动下载Android工具链
      run: |
        mkdir -p /tmp/android
        cd /tmp/android
        wget -q https://dl.google.com/android/repository/commandlinetools-linux-8512546_latest.zip -O cmdline-tools.zip
        unzip -q cmdline-tools.zip
        mv cmdline-tools tools
        mkdir -p tools/bin

    - name: 安装buildozer和依赖
      run: |
        pip install --upgrade pip
        pip install buildozer==1.2.0 cython==0.29.15

    - name: 构建APK
      env:
        ANDROID_SDK_ROOT: /tmp/android
        ANDROID_HOME: /tmp/android
        BUILDOZER_ANDROID_SDK_HOME: /tmp/android
        PYTHONUNBUFFERED: 1
      run: |
        cd kivy_app
        rm -rf .buildozer bin
        mkdir -p bin
        echo '[app]\ntitle = License Plate Recognition\npackage.name = licenseplaterecognition\npackage.domain = org.example\nsource.dir = .\nsource.include_exts = py,png,jpg,kv\nrequirements = python3,kivy==2.0.0,opencv-python,numpy,pillow\norientation = landscape\n\n[android]\nandroid.permissions = CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE\nandroid.api = 30\nandroid.minapi = 21\nandroid.ndk = 21.4.7075529\nandroid.use_androidx = True\nfullscreen = 0' > buildozer.spec
        buildozer android debug

    - name: 上传结果
      if: always()
      uses: actions/upload-artifact@v3
      with:
        name: license-plate-recognition-results
        path: |
          kivy_app/bin/
          kivy_app/*.log
```

### 方案3：使用GitHub Pages部署Web版本（替代方案）
如果Android构建持续失败，考虑将应用转换为Web版本：

```yaml
name: Deploy Web Version

on:
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: 设置Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'

    - name: 安装依赖
      run: |
        pip install --upgrade pip
        pip install flask opencv-python numpy pillow

    - name: 构建Web应用
      run: |
        mkdir -p web_app
        cp -r app.py license_plate_recognition.py static web_app/
        echo "Web app ready!"

    - name: 部署到GitHub Pages
      uses: peaceiris/actions-gh-pages@v3
      with:
        github_token: ${{ secrets.GITHUB_TOKEN }}
        publish_dir: ./web_app
```

## 实施步骤

1. **选择方案**：优先尝试方案1（预构建镜像）
2. **创建工作流**：在GitHub上创建新的workflow文件
3. **复制代码**：粘贴选择的方案代码
4. **触发构建**：手动运行工作流
5. **下载APK**：构建成功后从Artifacts下载

## 关键优势

- **绕过bug**：完全避开有问题的buildozer download函数
- **稳定性高**：使用经过测试的预构建环境
- **配置简单**：减少复杂的依赖管理
- **快速构建**：预构建镜像包含所有必要工具

这个方案应该能彻底解决"read of closed file"错误！