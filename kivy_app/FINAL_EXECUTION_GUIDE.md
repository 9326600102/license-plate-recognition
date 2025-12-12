# 最终构建执行指南

## 1. 问题分析
用户在使用GitHub Actions构建Android APK时遇到了`ValueError: read of closed file`错误，这是由于buildozer与Python 3.10+ urllib库的兼容性问题导致的。

## 2. 解决方案
我已经创建了两个修复版的GitHub Actions工作流文件：

### 2.1 中文版本（可能存在编码问题）
- **文件名**：`build-apk-final.yml`
- **位置**：`c:\Users\86183\Documents\trae_projects\app\kivy_app\build-apk-final.yml`

### 2.2 英文版本（推荐使用）
- **文件名**：`build-apk-final-english.yml`
- **位置**：`c:\Users\86183\Documents\trae_projects\app\kivy_app\build-apk-final-english.yml`
- **优点**：没有中文编码问题，更适合GitHub Actions环境

## 3. 使用方法

### 3.1 在GitHub上设置工作流

1. **登录GitHub**，进入您的仓库 `932660012/qpsb`

2. **进入Actions**：
   - 点击顶部导航栏的「Actions」选项卡

3. **创建新工作流**：
   - 点击「New workflow」按钮
   - 选择「Set up a workflow yourself」

4. **配置工作流文件**：
   - 在编辑器页面，将文件名改为 `build-apk-final.yml`
   - 清空默认内容
   - 打开本地的 `build-apk-final-english.yml` 文件
   - 复制所有内容到GitHub编辑器中

5. **提交工作流**：
   - 点击右上角的「Start commit」按钮
   - 填写提交信息（例如："Add final Android build workflow"）
   - 点击「Commit new file」按钮

### 3.2 触发构建

1. **进入工作流页面**：
   - 在仓库的Actions页面，找到刚刚创建的「Build Android APK (Final Solution)」工作流

2. **手动触发构建**：
   - 点击工作流名称
   - 点击「Run workflow」按钮
   - 在弹出的窗口中，点击「Run workflow」确认触发

### 3.3 查看构建进度

1. **查看实时日志**：
   - 在工作流运行记录中，点击正在运行的构建
   - 点击「build」任务
   - 点击「Use pre-configured Android build environment」步骤
   - 可以看到实时的构建日志

2. **构建完成时间**：
   - 完整构建过程大约需要30-60分钟
   - 耐心等待构建完成

### 3.4 下载构建好的APK

1. **构建完成后**：
   - 在构建日志页面，找到「Artifacts」部分
   - 点击「license-plate-recognition-apk」进行下载

2. **安装APK**：
   - 将下载的APK文件传输到Android设备
   - 允许安装来自未知来源的应用
   - 安装并打开应用

## 4. 工作流特点

- **使用预配置的Docker镜像**：`kivy/buildozer:stable`，避免了环境配置问题
- **自动创建buildozer.spec文件**：确保使用正确的配置
- **完整的权限设置**：包括相机和存储权限
- **产物自动上传**：构建好的APK和日志会自动上传到GitHub Artifacts
- **仅手动触发**：避免不必要的自动构建

## 5. 可能的问题及解决方法

### 5.1 构建超时
- **原因**：构建过程超过了设置的120分钟限制
- **解决方法**：检查构建日志，确定哪个步骤耗时最长，优化相关配置

### 5.2 依赖安装失败
- **原因**：网络问题或依赖版本不兼容
- **解决方法**：检查构建日志中的错误信息，调整requirements中的依赖版本

### 5.3 APK安装失败
- **原因**：Android版本不兼容或权限设置问题
- **解决方法**：确保设备Android版本≥21，检查应用权限设置

## 6. 联系方式

如果遇到问题，可以在GitHub仓库中创建Issue，或联系项目维护者获取帮助。

---

**祝您构建成功！**