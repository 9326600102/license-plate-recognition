# APK构建更新操作指南

本指南将帮助您更新GitHub仓库中的配置文件并重新触发APK构建。

## 准备工作
确保您已安装Git客户端（如未安装，可通过[Git官网](https://git-scm.com/downloads)下载）。

## 方法一：通过GitHub网页界面操作（推荐新手使用）

### 步骤1：登录GitHub并打开仓库
1. 打开浏览器访问[GitHub](https://github.com/)
2. 登录您的GitHub账号
3. 导航到您的项目仓库

### 步骤2：更新buildozer.spec文件
1. 在仓库中找到`kivy_app/buildozer.spec`文件
2. 点击文件名打开文件内容
3. 点击右上角的铅笔图标（编辑按钮）
4. 复制以下最新配置内容：

```ini
[app]

# (str) Title of your application
title = License Plate Recognition

# (str) Package name
package.name = licenseplaterecognition

# (str) Package domain (needed for android/ios packaging)
package.domain = org.example

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas

# (list) List of inclusions using pattern matching
source.include_patterns = assets/*,images/*.png

# (list) Source files to exclude (let empty to not exclude anything)
source.exclude_exts = spec

# (list) List of directory to exclude (let empty to not exclude anything)
source.exclude_dirs = venv,test,__pycache__

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,data/audio/*.wav

# (str) Application versioning (method 1)
version = 0.1

# (str) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy==2.1.0,opencv-python,numpy,pytesseract,pillow

# (str) Custom source folders for requirements
# Sets custom source for any requirements with recipes
#requirements.source.kivy = ../../kivy

# (str) Supported orientation (one of landscape, portrait, landscape-reverse, portrait-reverse)
orientation = landscape,portrait

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (int) Android SDK version to use
# android.sdk is deprecated and should not be set

# (str) Android NDK version to use
android.ndk = 25.1.8937393

# (int) Android NDK API to use. This is the minimum API your app will support, it should usually match android.minapi.
android.ndk_api = 21

# (bool) Use --private data storage (True) or --dir public storage (False)
android.private_storage = True

# (str) Android entry point, default is ok for Kivy-based app
android.entrypoint = org.kivy.android.PythonActivity

# (str) Android app theme, default is ok for Kivy-based app
android.apptheme = android:style/Theme.NoTitleBar

# (list) Android additional libraries to copy into libs/armeabi
#android.add_libs_armeabi = libs/android/*.so

# (str) Android logcat filters to use
android.logcat_filters = *:S python:D

# (bool) Use AndroidX support library
android.use_androidx = True

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path = 

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path = 

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path = 

# (bool) If True, then skip trying to update the Android SDK
# This can be useful to avoid excess Internet downloads or save time
#android.skip_update = False

# (bool) If True, then automatically accept SDK license
sdk.accept_license = True

# (str) Full name including package path of the Java class that implements Android Activity
# use that parameter together with android.entrypoint to set custom Java class instead of PythonActivity
#android.activity_class_name = org.kivy.android.PythonActivity

# (list) Pattern to whitelist for the whole project
#android.whitelist = 

# (str) Path to a custom whitelist file
#android.whitelist_src = 

# (str) Path to a custom main.java file
#android.mainjava_src = 

# (str) Path to a custom AndroidManifest.xml file
#android.manifest_src = 

# (str) Path to a custom build.xml file
#android.build_src = 

# (str) Path to a custom styles.xml file
#android.styles_src = 

# (list) List of Java .jar files to add to the libs folder
#android.add_jars = foo.jar,bar.jar,path/to/baz.jar

# (list) List of Java files to add to the android project (can be java or a directory containing the files)
#android.add_src = 

# (list) Android AAR archives to add
#android.add_aars = 

# (list) Gradle dependencies to add
#android.gradle_dependencies = 

# (list) rules to exclude various files
#android.add_excludes = assets/*.mp3

# (bool) Copy library instead of making a libpymodules.so
#android.copy_libs = 1

# (list) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a,armeabi-v7a

#
# Buildozer storage directory
#
# (str) Directory path to buildozer artifacts
# This directory is used to store all the buildozer generated files
# (like the build environment, the generated packages, etc.)
build_dir = ./.buildozer

# (bool) If true, then verbose output from buildozer will be shown
verbose = 2

# (bool) If true, then buildozer will use color into the output
color = 1
```

5. 替换文件中的所有内容，然后点击页面底部的"Commit changes"按钮
6. 在弹出的窗口中，输入提交信息（如："Update buildozer.spec - remove deprecated android.sdk config"），然后点击"Commit changes"

### 步骤3：更新GitHub Actions工作流文件
1. 在仓库中找到`kivy_app/.github/workflows/build-apk.yml`文件
2. 点击文件名打开文件内容
3. 点击右上角的铅笔图标（编辑按钮）
4. 复制以下最新工作流内容：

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
    - uses: actions/checkout@v4

    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-version: '3.10'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install buildozer==1.5.0 cython==0.29.32

    - name: Install system dependencies
      run: |
        sudo apt update
        sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtiff5-dev libfreetype6-dev liblcms2-dev libwebp-dev tcl8.6-dev tk8.6-dev python3-tk libharfbuzz-dev libfribidi-dev libxcb1-dev

    - name: Clean previous builds
      run: |
        cd kivy_app
        rm -rf .buildozer
        rm -rf bin
        mkdir -p bin

    - name: Build APK
      run: |
        cd kivy_app
        buildozer -v android debug

    - name: Upload APK
      uses: actions/upload-artifact@v4
      with:
        name: license-plate-recognition-apk
        path: kivy_app/bin/*.apk
```

5. 替换文件中的所有内容，然后点击页面底部的"Commit changes"按钮
6. 在弹出的窗口中，输入提交信息（如："Update build-apk.yml - specify buildozer version and add clean step"），然后点击"Commit changes"

### 步骤4：重新触发GitHub Actions构建
1. 在GitHub仓库页面，点击顶部的"Actions"选项卡
2. 在左侧的工作流列表中，点击"Build Android APK"
3. 点击页面右侧的"Run workflow"按钮
4. 在弹出的窗口中，选择"main"分支，然后点击"Run workflow"

### 步骤5：下载生成的APK文件
1. 在GitHub Actions构建页面，等待构建完成（显示绿色的"Success"标识）
2. 点击构建记录进入详细页面
3. 在页面底部的"Artifacts"部分，点击"license-plate-recognition-apk"下载APK文件

## 方法二：通过Git命令行操作

### 步骤1：克隆仓库（如已克隆可跳过）
```bash
git clone <您的仓库URL>
cd <仓库目录>
```

### 步骤2：获取最新配置文件内容
1. 从本地工作区获取最新的buildozer.spec文件：
   ```bash
   # 复制本地更新后的文件到克隆的仓库
   copy "c:\Users\86183\Documents\trae_projects\app\kivy_app\buildozer.spec" "<仓库目录>\kivy_app\"
   copy "c:\Users\86183\Documents\trae_projects\app\kivy_app\.github\workflows\build-apk.yml" "<仓库目录>\kivy_app\.github\workflows\"
   ```

### 步骤3：提交并推送更改
```bash
# 切换到仓库目录
cd <仓库目录>

# 检查更改
git status

# 添加更改的文件
git add kivy_app/buildozer.spec
 git add kivy_app/.github/workflows/build-apk.yml

# 提交更改
git commit -m "Update build configurations for APK build"

# 推送到GitHub
git push origin main
```

### 步骤4：重新触发构建并下载APK
参考方法一中的步骤4和步骤5

## 验证安装
1. 将下载的APK文件传输到Android设备
2. 在设备上安装APK（可能需要允许"未知来源"安装）
3. 打开应用程序，测试车牌识别功能

## 常见问题解决
1. **构建失败**：检查GitHub Actions日志，查看具体错误信息
2. **安装失败**：确保设备允许安装未知来源的应用
3. **应用崩溃**：检查应用权限设置，确保已授予相机和存储权限

如有其他问题，请参考项目中的`BUILD_FAILURE_TROUBLESHOOTING_GUIDE.md`文档。