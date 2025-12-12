#!/usr/bin/env python3
"""
APK验证脚本
用于在构建完成后验证APK是否正常工作
"""

import os
import sys
import subprocess
import platform


def check_apk_exists(apk_path):
    """检查APK文件是否存在"""
    if os.path.exists(apk_path):
        print(f"✓ APK文件存在: {apk_path}")
        print(f"  文件大小: {os.path.getsize(apk_path) / (1024 * 1024):.2f} MB")
        return True
    else:
        print(f"✗ APK文件不存在: {apk_path}")
        return False


def get_apk_info(apk_path):
    """获取APK信息（需要安装aapt工具）"""
    try:
        if platform.system() == "Windows":
            aapt_path = "aapt.exe"
        else:
            aapt_path = "aapt"
        
        result = subprocess.run(
            [aapt_path, "dump", "badging", apk_path],
            capture_output=True,
            text=True,
            check=True
        )
        
        print("\n✓ APK信息获取成功:")
        for line in result.stdout.splitlines():
            if line.startswith("package:") or line.startswith("application-label:") or line.startswith("sdkVersion:"):
                print(f"  {line}")
                
        return True
        
    except FileNotFoundError:
        print("\n⚠️  aapt工具未安装，无法获取APK详细信息")
        print("   请安装Android SDK Build Tools并将aapt添加到PATH中")
        return False
    except subprocess.CalledProcessError:
        print("\n✗ 获取APK信息失败")
        return False


def verify_app_structure():
    """验证应用结构是否正确"""
    print("\n🔍 验证应用结构:")
    
    required_files = [
        "main.py",
        "license_plate_detector.py",
        "buildozer.spec"
    ]
    
    all_files_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} 存在")
        else:
            print(f"✗ {file} 不存在")
            all_files_exist = False
    
    return all_files_exist


def main():
    print("🚀 APK构建验证脚本")
    print("=" * 50)
    
    # 检查当前目录
    print(f"当前目录: {os.getcwd()}")
    
    # 验证应用结构
    verify_app_structure()
    
    # 检查APK文件
    apk_pattern = "bin/*.apk"
    print(f"\n🔍 查找APK文件: {apk_pattern}")
    
    import glob
    apk_files = glob.glob(apk_pattern)
    
    if not apk_files:
        print("✗ 未找到APK文件")
        print("  请先运行构建命令: buildozer android debug")
        return 1
    
    # 检查第一个APK文件
    apk_path = apk_files[0]
    if check_apk_exists(apk_path):
        get_apk_info(apk_path)
    
    print("\n🎉 验证完成！")
    print("\n📋 下一步操作:")
    print("1. 将APK文件传输到Android设备")
    print("2. 允许安装来自未知来源的应用")
    print("3. 安装并打开应用")
    print("4. 测试车牌识别功能")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
