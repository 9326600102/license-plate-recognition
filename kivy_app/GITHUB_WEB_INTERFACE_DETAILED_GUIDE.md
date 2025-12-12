# GitHub网页界面详细操作指南

本指南将提供**超级详细**的GitHub网页界面操作步骤，包括每一步的点击位置和操作方法。

## 准备工作
1. 确保您已登录GitHub账号
2. 确保您有项目仓库的编辑权限

## 一、更新buildozer.spec文件（移除android.sdk配置）

### 步骤1：打开GitHub并导航到仓库
1. 打开浏览器，访问 [GitHub官网](https://github.com/)
2. 登录您的GitHub账号（如果尚未登录）
3. 在页面右上角，点击您的头像，然后选择"Your repositories"（您的仓库）
4. 在仓库列表中，找到您的车牌识别项目仓库，点击仓库名称进入

### 步骤2：找到buildozer.spec文件
1. 在仓库主页，您会看到一个文件列表
2. 找到名为`kivy_app`的文件夹，点击进入
3. 在`kivy_app`文件夹中，找到名为`buildozer.spec`的文件bubuild-apk-final.yml
4. **点击文件名**打开该文件（不要点击文件名前的复选框）

### 步骤3：进入编辑模式
1. 文件打开后，您会看到文件内容
2. 在文件内容的**右上角**，找到一个**铅笔图标**（✏️）
3. **点击铅笔图标**进入编辑模式

### 步骤4：移除android.sdk配置项
1. 在编辑模式下，您可以修改文件内容
2. 使用浏览器的搜索功能（按`Ctrl+F`或`Cmd+F`）
3. 在搜索框中输入`android.sdk`
4. 找到以下内容：
   ```ini
   # (int) Android SDK version to use
   android.sdk = 33
   ```
5. 将这两行修改为：
   ```ini
   # (int) Android SDK version to use
   # android.sdk is deprecated and should not be set
   ```
   - 具体操作：删除`android.sdk = 33`这一行，替换为`# android.sdk is deprecated and should not be set`

### 步骤5：保存更改
1. 滚动到页面**最底部**
2. 在"Commit changes"（提交更改）区域，输入提交信息：
   ```
   Update buildozer.spec - remove deprecated android.sdk config
   ```
3. 保持默认选择"Commit directly to the main branch"（直接提交到main分支）
4. **点击绿色的"Commit changes"按钮**保存更改

## 二、更新GitHub Actions工作流文件

### 步骤1：找到build-apk.yml文件
1. 在仓库主页，进入`kivy_app`文件夹
2. 找到名为`.github`的文件夹（注意前面有个点），点击进入
3. 在`.github`文件夹中，找到名为`workflows`的文件夹，点击进入
4. 在`workflows`文件夹中，找到名为`build-apk.yml`的文件
5. **点击文件名**打开该文件

### 步骤2：进入编辑模式
1. 文件打开后，**点击右上角的铅笔图标**进入编辑模式

### 步骤3：更新buildozer版本
1. 使用浏览器的搜索功能（按`Ctrl+F`或`Cmd+F`）
2. 搜索`buildozer cython`
3. 找到以下内容（如果是旧版本）：
   ```yaml
   pip install buildozer cython==0.29.32
   ```
   或者
   ```yaml
   pip install buildozer==1.5.0 cython==0.29.32
   ```
4. 修改为：
   ```yaml
   pip install buildozer==1.4.0 cython==0.29.32
   ```

### 步骤4：添加构建前清理步骤
1. 使用浏览器的搜索功能，搜索`- name: Build APK`
2. 找到以下内容：
   ```yaml
   - name: Build APK
     run: |
       cd kivy_app
       buildozer -v android debug
   ```
3. 在这部分内容的**前面**添加清理步骤，并更新Build APK步骤：
   ```yaml
   - name: Clean previous builds
     run: |
       cd kivy_app
       rm -rf .buildozer
       rm -rf bin
       mkdir -p bin

   - name: Build APK
     env:
       PYTHONUNBUFFERED: 1
     run: |
       cd kivy_app
       buildozer -v android debug 2>&1 | tee build.log
   ```

### 步骤5：保存更改
1. 滚动到页面**最底部**
2. 在"Commit changes"区域，输入提交信息：
   ```
   Update build-apk.yml - specify buildozer version and add clean step
   ```
3. 保持默认选择"Commit directly to the main branch"
4. **点击绿色的"Commit changes"按钮**保存更改

## 三、重新触发GitHub Actions构建

### 步骤1：进入Actions页面
1. 在仓库主页的顶部导航栏，找到并**点击"Actions"标签**
2. 您会看到所有的工作流运行记录

### 步骤2：重新运行工作流
1. 在页面左侧的工作流列表中，找到"Build Android APK"工作流
2. 点击工作流名称进入详细页面
3. 在页面**右侧**，找到并**点击"Run workflow"按钮**（绿色按钮）
4. 在弹出的窗口中：
   - 确保"Use workflow from"选择的是"main"分支
   - 不要修改其他选项
   - **点击绿色的"Run workflow"按钮**重新触发构建

## 四、下载生成的APK文件

### 步骤1：等待构建完成
1. 在Actions页面，您会看到新的构建正在运行
2. 构建状态会显示为"in progress"（进行中）
3. 等待构建完成，状态会变为"Success"（成功，绿色图标）

### 步骤2：下载APK文件
1. 点击成功的构建记录进入详细页面
2. 滚动到页面**最底部**
3. 在"Artifacts"（产物）部分，找到"license-plate-recognition-apk"
4. **点击产物名称**下载APK文件

## 五、验证安装

### 步骤1：安装APK到Android设备
1. 将下载的APK文件传输到Android设备（可以通过USB、邮件、云存储等方式）
2. 在Android设备上，找到并点击APK文件
3. 如果提示"安装被阻止"，点击"设置"并允许"未知来源"安装
4. 点击"安装"按钮完成安装

### 步骤2：测试应用功能
1. 安装完成后，点击"打开"启动应用
2. 授予应用相机和存储权限
3. 测试车牌识别功能是否正常工作

## 六、常见问题解决

### 问题1：找不到文件
- 确保您在正确的仓库中
- 确保您点击了正确的文件夹路径：`kivy_app` → `.github` → `workflows`
- 文件名区分大小写，确保拼写正确

### 问题2：无法编辑文件
- 确保您有仓库的编辑权限
- 确保您没有处于只读模式

### 问题3：构建失败
- 进入Actions页面查看构建日志
- 常见错误原因：依赖问题、配置错误、网络问题
- 可以参考项目中的`BUILD_FAILURE_TROUBLESHOOTING_GUIDE.md`文档

### 问题4：应用崩溃
- 确保设备Android版本符合要求（最低Android 5.0，API 21）
- 确保授予了相机和存储权限
- 尝试重启设备后重新打开应用

## 七、联系方式
如果您在操作过程中遇到任何问题，可以参考项目中的其他指南文档，或者搜索GitHub官方帮助文档。