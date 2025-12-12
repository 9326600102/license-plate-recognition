# Android APK构建失败故障排除指南

当使用Buildozer构建Android APK时遇到失败，可能有多种原因。本指南将帮助您分析和解决常见问题。

## 步骤1：查看详细的构建日志

1. 登录GitHub并访问您的仓库：`https://github.com/932600102/cpsb`
2. 点击**Actions**选项卡
3. 点击最近失败的构建任务
4. 向下滚动查看完整的构建日志，特别注意红色错误信息
5. 查找包含"Error:"、"Failed:"、"Exception:"等关键词的行

## 步骤2：分析常见构建失败原因

### 原因1：依赖项兼容性问题

**症状**：构建过程中出现依赖项安装失败或版本冲突错误。

**解决方案**：
- 确保所有依赖项都支持Android平台
- 避免使用"-headless"版本的库（如opencv-python-headless），这些版本不适合移动设备
- 尝试固定依赖项的版本，避免自动升级到不兼容的版本

### 原因2：Android SDK/NDK版本问题

**症状**：构建过程中出现SDK或NDK相关错误。

**解决方案**：
- 确保buildozer.spec文件中的SDK/NDK版本设置正确
- 检查是否有`sdk.accept_license = True`配置
- 尝试使用更稳定的SDK/NDK版本组合

### 原因3：权限或配置问题

**症状**：构建过程中出现权限错误或配置错误。

**解决方案**：
- 确保buildozer.spec文件中的包名、域名等配置正确
- 检查Android权限设置是否合理
- 确保项目结构符合Buildozer的要求（main.py在根目录）

## 步骤3：尝试清理构建环境

1. 在GitHub Actions中，点击"Re-run all jobs"按钮重新运行构建
2. 如果问题仍然存在，可以尝试：
   - 更新Buildozer版本
   - 更改Android API级别
   - 调整依赖项列表

## 步骤4：优化构建配置

以下是一些优化buildozer.spec文件的建议：

```ini
# 使用适合Android的依赖项
requirements = python3,kivy==2.1.0,opencv-python,numpy,pytesseract,pillow

# 确保正确的Android权限
android.permissions = CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# 设置合适的Android API级别
android.api = 31
android.minapi = 21

# 启用自动接受SDK许可证
sdk.accept_license = True

# 指定支持的CPU架构
android.archs = arm64-v8a,armeabi-v7a
```

## 步骤5：替代构建方法

如果GitHub Actions构建持续失败，可以考虑以下替代方法：

### 方法1：本地构建（Windows）

1. 安装WSL2（Windows Subsystem for Linux）
2. 在WSL2中安装Buildozer和所需依赖
3. 运行`buildozer android debug`命令

### 方法2：使用Docker

1. 使用预配置的Buildozer Docker镜像
2. 运行`docker run -v $(pwd):/home/user/hostcwd -t kivy/buildozer android debug`

## 步骤6：常见错误及其解决方案

### 错误："Failed to install opencv-python-headless"
**解决方案**：将`opencv-python-headless`替换为`opencv-python`

### 错误："SDK license not accepted"
**解决方案**：在buildozer.spec中添加`sdk.accept_license = True`

### 错误："Main.py not found"
**解决方案**：确保main.py文件位于项目根目录，并且source.dir设置为"."

## 步骤7：联系支持

如果您尝试了以上所有方法仍然无法解决问题：
1. 检查GitHub Actions的完整构建日志
2. 复制详细的错误信息
3. 搜索相关错误信息获取更多解决方案
4. 考虑在Kivy或Buildozer社区寻求帮助

如果您需要进一步的帮助，请随时提供详细的错误日志，我将尽力为您提供更具体的解决方案！