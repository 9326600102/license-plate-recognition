from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os
import cv2
from license_plate_recognition import process_image

app = Flask(__name__)

# 配置上传文件夹
UPLOAD_FOLDER = 'static/uploads'
OUTPUT_FOLDER = 'static/outputs'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['OUTPUT_FOLDER'] = OUTPUT_FOLDER

# 确保上传和输出文件夹存在
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def allowed_file(filename):
    """检查文件是否是允许的图像格式"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """处理文件上传"""
    # 检查是否有文件被上传
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    
    # 如果用户没有选择文件，浏览器也会提交一个空的part
    if file.filename == '':
        return redirect(request.url)
    
    if file and allowed_file(file.filename):
        # 保存上传的文件
        filename = file.filename
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        # 处理图像并识别车牌
        result_image, license_plate, license_text = process_image(file_path)
        
        # 保存处理后的图像
        output_filename = 'result_' + filename
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        cv2.imwrite(output_path, result_image)
        
        # 保存车牌图像（如果检测到）
        license_plate_filename = None
        if license_plate is not None:
            license_plate_filename = 'plate_' + filename
            license_plate_path = os.path.join(app.config['OUTPUT_FOLDER'], license_plate_filename)
            cv2.imwrite(license_plate_path, license_plate)
        
        # 显示结果页面
        return render_template('result.html', 
                               original_image=os.path.join('uploads', filename),
                               result_image=os.path.join('outputs', output_filename),
                               license_plate_image=os.path.join('outputs', license_plate_filename) if license_plate_filename else None,
                               license_text=license_text)
    
    return redirect(request.url)

@app.route('/static/<path:filename>')
def static_file(filename):
    """提供静态文件"""
    return send_from_directory('static', filename)

if __name__ == '__main__':
    app.run(debug=True)