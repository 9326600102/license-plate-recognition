# 更新GitHub上的构建配置文件

由于当前使用的GitHub Actions动作版本已弃用，导致构建失败。我们需要更新build-apk.yml文件到最新版本。

## 步骤1：打开GitHub上的构建配置文件

1. 登录GitHub并导航到您的仓库：`https://github.com/932600102/cpsb`
2. 点击**Code**（代码）选项卡
3. 在文件列表中找到并点击**`.github`**目录
4. 点击进入**`workflows`**目录
5. 找到**`build-apk.yml`**文件，点击文件名打开

## 步骤2：编辑构建配置文件

1. 在文件页面的右上角，点击**✏️ Edit**（编辑）按钮
2. 全选并删除当前文件中的所有内容

## 步骤3：复制最新的配置内容

1. 打开本地更新后的文件：`c:\Users\86183\Documents\trae_projects\app\kivy_app\BUILD_APK_YML_CONTENT.txt`
2. 全选并复制文件中的所有内容
3. 回到GitHub的编辑页面，在编辑区域粘贴刚才复制的内容

## 步骤4：提交更新

1. 向下滚动到页面底部，在"Commit changes"（提交更改）部分：
   - 在"Commit message"（提交信息）框中输入：`Update GitHub Actions workflow versions`
   - 在"Add an optional extended description"（添加可选的详细描述）框中输入：`Updated deprecated GitHub Actions to latest versions to fix build failures`
   - 确保选择了"Commit directly to the main branch"（直接提交到主分支）
2. 点击**Commit changes**（提交更改）按钮

## 步骤5：重新触发构建

1. 点击仓库顶部的**Actions**（Actions）选项卡
2. 您应该能看到"Build Android APK"工作流
3. 点击**Run workflow**（运行工作流）按钮手动触发构建
4. 等待构建完成，状态变为绿色

## 步骤6：下载APK

构建成功后：
1. 点击构建任务
2. 向下滚动到"Artifacts"（构建产物）部分
3. 点击"license-plate-recognition-apk"下载生成的APK文件

## 更新的主要内容

我们将以下GitHub Actions动作更新到了最新版本：

- `actions/checkout@v3` → `actions/checkout@v4`
- `actions/setup-python@v4` → `actions/setup-python@v5`
- `actions/upload-artifact@v3` → `actions/upload-artifact@v4`

这些更新解决了构建过程中出现的弃用警告和错误。

如果您在操作过程中遇到任何问题，请随时告诉我！