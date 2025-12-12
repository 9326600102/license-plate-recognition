# 更新工作流配置以解决目录问题

## 为什么需要更新

构建失败的最新原因是**工作目录不正确**。GitHub Actions在根目录下运行`buildozer`命令，但`buildozer.spec`文件实际位于`kivy_app`目录中。

## 主要更改

在`build-apk.yml`文件中添加了目录切换命令：

```yaml
- name: Build APK
  run: |
    cd kivy_app  # 添加这一行来切换到正确的目录
    buildozer -v android debug

- name: Upload APK
  uses: actions/upload-artifact@v4
  with:
    name: license-plate-recognition-apk
    path: kivy_app/bin/*.apk  # 更新路径以匹配新的构建位置
```

## 如何更新GitHub上的工作流文件

### 步骤1：获取更新后的配置

打开本地文件：`c:\Users\86183\Documents\trae_projects\app\kivy_app\BUILD_APK_YML_CONTENT.txt`
- 全选并复制所有内容

### 步骤2：更新GitHub上的文件

1. 登录GitHub访问仓库：`https://github.com/932600102/cpsb`
2. 点击**Code**选项卡 → 进入`.github/workflows`目录
3. 点击`build-apk.yml`文件，然后点击右上角的**✏️ Edit**按钮
4. 全选（Ctrl+A）并删除当前内容
5. 粘贴（Ctrl+V）您刚刚复制的更新后的配置内容
6. 向下滚动到页面底部，在**Commit changes**部分：
   - 输入标题：`Fix build directory issue in workflow`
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

如果遇到问题，可以参考`BUILD_FAILURE_TROUBLESHOOTING_GUIDE.md`文件获取更多帮助。