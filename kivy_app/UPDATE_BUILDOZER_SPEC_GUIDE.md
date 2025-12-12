# 更新buildozer.spec配置文件指南

## 为什么需要更新

构建失败的主要原因是buildozer.spec文件中存在**重复的配置项**和**版本号不一致**的问题。我已经优化了本地配置文件，现在需要将这些更改同步到GitHub上。

## 主要优化内容

1. **移除重复配置项**：删除了所有重复的Android平台配置
2. **统一版本号**：
   - 将 `android.api` 从 31 更新到 33
   - 将 `android.sdk` 从 24 更新到 33  
   - 将 `android.ndk` 从 25b 更新到 25.1.8937393
3. **保持最小API版本**：`android.minapi = 21`（支持Android 5.0及以上版本）

## 如何更新GitHub上的配置文件

### 步骤1：获取本地优化后的配置

1. 打开本地文件：`c:\Users\86183\Documents\trae_projects\app\kivy_app\buildozer.spec`
2. 全选（Ctrl+A）并复制（Ctrl+C）所有内容

### 步骤2：更新GitHub上的文件

1. 登录GitHub并访问您的仓库：`https://github.com/932600102/cpsb`
2. 点击**Code**选项卡 → 进入`kivy_app`目录
3. 点击`buildozer.spec`文件，然后点击右上角的**✏️ Edit**按钮
4. 全选（Ctrl+A）并删除当前内容
5. 粘贴（Ctrl+V）您刚刚复制的优化后的配置内容
6. 向下滚动到页面底部，在**Commit changes**部分：
   - 输入标题：`Optimize buildozer.spec configuration for Android`
   - 可选：添加详细描述
   - 选择**Commit directly to the main branch**
7. 点击**Commit changes**按钮

### 步骤3：重新触发构建

1. 点击仓库顶部的**Actions**选项卡
2. 点击**Run workflow**按钮手动触发构建
3. 等待构建完成（状态变绿）

### 步骤4：下载APK

构建成功后：
- 点击构建任务
- 向下滚动到"Artifacts"部分
- 下载生成的APK文件

## 验证构建结果

构建完成后，您可以：
1. 检查构建日志是否有错误
2. 下载并安装APK到Android设备
3. 测试应用功能是否正常

## 常见问题

如果构建仍然失败：
- 查看构建日志中的详细错误信息
- 检查是否有其他依赖项问题
- 确认所有配置项都已正确设置

如果遇到问题，可以参考`BUILD_FAILURE_TROUBLESHOOTING_GUIDE.md`文件获取更多帮助。