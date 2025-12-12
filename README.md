# 手机车牌识别系统

一个基于Python的手机车牌识别软件，使用OpenCV进行图像处理，Tesseract OCR进行文字识别，Flask提供Web界面。

## 功能特点

- 上传包含车牌的图像
- 自动检测图像中的车牌区域
- 识别车牌上的文字信息
- 显示处理结果和识别的车牌号码

## 安装要求

### 1. Python环境

确保您的系统已安装Python 3.6或更高版本。

### 2. 依赖包

使用pip安装所需的依赖包：

```bash
pip install -r requirements.txt
```

### 3. Tesseract OCR

需要安装Tesseract OCR引擎：

#### Windows用户：
1. 下载安装程序：https://github.com/UB-Mannheim/tesseract/wiki
2. 安装时记住安装路径
3. 在`license_plate_recognition.py`文件中修改Tesseract的路径：
   ```python
   pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
   ```

#### macOS用户：
```bash
brew install tesseract
```

#### Linux用户：
```bash
sudo apt-get install tesseract-ocr
```

## 使用方法

1. 启动Flask应用：

```bash
python app.py
```

2. 在浏览器中打开：http://localhost:5000

3. 上传包含车牌的照片

4. 点击"识别车牌"按钮

5. 查看识别结果

## 项目结构

```
.
├── app.py                    # Flask应用主文件
├── license_plate_recognition.py  # 车牌识别核心功能
├── requirements.txt          # 依赖包列表
├── README.md                 # 项目说明
└── static/
    ├── uploads/              # 上传的原始图像
    ├── outputs/              # 处理后的结果图像
    └── templates/
        ├── index.html        # 上传页面
        └── result.html       # 结果显示页面
```

## 技术原理

1. **图像预处理**：将图像转换为灰度图，应用高斯模糊，使用自适应阈值进行二值化，应用形态学操作增强字符。

2. **车牌检测**：通过查找轮廓，筛选出符合车牌宽高比的四边形区域。

3. **文字识别**：使用Tesseract OCR引擎识别车牌上的文字，并清理识别结果。

## 注意事项

- 确保照片清晰，车牌完整可见
- 尽量避免光线过暗或过亮的环境
- 支持的图像格式：PNG、JPG、JPEG、GIF
- 识别率受图像质量影响较大

## 改进方向

- 使用深度学习模型提高车牌检测准确率
- 支持视频流实时识别
- 增加多种车牌类型的支持
- 优化移动端适配