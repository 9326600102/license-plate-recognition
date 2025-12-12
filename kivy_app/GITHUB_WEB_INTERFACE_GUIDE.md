# GitHub网页界面操作指南：添加构建配置文件

由于本地Git命令无法使用，我们需要通过GitHub网页界面手动添加构建配置文件。

## 步骤1：检查GitHub仓库是否已有.github/workflows目录

1. 打开浏览器，登录GitHub并导航到您的仓库：`https://github.com/932600102/cpsb`
2. 在仓库页面顶部，点击**Code**选项卡（代码选项卡）
3. 在文件列表中，查找是否有**`.github`**目录（注意：这是隐藏目录，以点开头）
4. 如果没有找到`.github`目录，继续执行步骤2
5. 如果找到了`.github`目录，点击进入查看是否有`workflows`子目录

## 步骤2：在GitHub上创建.github/workflows目录结构

### 方法A：直接创建完整路径（推荐）

1. 在仓库代码页面，点击右上角的**Add file**（添加文件）按钮
2. 选择**Create new file**（创建新文件）
3. 在文件名输入框中，直接输入完整路径：` .github/workflows/build-apk.yml`（注意前面有空格）
4. GitHub会自动识别路径并创建所需的目录结构

### 方法B：逐步创建目录

如果方法A不起作用，可以尝试逐步创建目录：

1. 创建`.github`目录：
   - 点击**Add file** → **Create new file**
   - 输入文件名：`.github/`（注意末尾有斜杠）
   - 向下滚动到页面底部，点击**Commit new file**（提交新文件）

2. 创建`workflows`子目录：
   - 点击进入`.github`目录
   - 点击**Add file** → **Create new file**
   - 输入文件名：`workflows/`（注意末尾有斜杠）
   - 向下滚动到页面底部，点击**Commit new file**（提交新文件）

3. 进入`workflows`目录准备创建文件

## 步骤3：创建build-apk.yml文件并粘贴内容

1. 打开本地文件：`c:\Users\86183\Documents\trae_projects\app\kivy_app\BUILD_APK_YML_CONTENT.txt`
2. 全选并复制文件中的所有内容
3. 回到GitHub网页的文件创建页面（方法A的第3步或方法B的第3步）
4. 在文件编辑区域（大文本框）粘贴刚才复制的内容
5. 在页面底部的"Commit new file"部分：
   - 在"Commit message"框中输入：`Add GitHub Actions workflow for APK build`
   - 确保选择了"Commit directly to the main branch"（直接提交到主分支）
   - 点击**Commit new file**按钮

## 步骤4：触发GitHub Actions构建

1. 在仓库页面顶部，点击**Actions**选项卡（Actions选项卡）
2. 您应该能看到一个名为"Build Android APK"的工作流
3. 如果工作流没有自动开始运行，点击**Run workflow**按钮手动触发构建

## 步骤5：验证构建成功并下载APK

1. 在Actions页面，等待构建任务完成（状态会变为绿色的对勾）
2. 点击构建任务的名称（如"Build Android APK #1"）
3. 向下滚动页面，找到"Artifacts"（构建产物）部分
4. 点击"license-plate-recognition-apk"下载生成的APK文件

## 故障排除

如果遇到问题：

1. **文件路径错误**：确保输入的路径是`.github/workflows/build-apk.yml`（注意大小写和拼写）
2. **权限问题**：确保您有仓库的写入权限
3. **构建失败**：在Actions页面查看构建日志，找出错误原因
4. **找不到Artifacts**：确保build-apk.yml文件内容正确，特别是"Upload APK"部分的路径

如果需要进一步帮助，请随时告诉我！