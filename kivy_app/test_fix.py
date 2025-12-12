import subprocess
import sys
import os

# 测试脚本用于验证修复方案

def run_command(cmd, shell=True):
    """运行命令并返回结果"""
    try:
        result = subprocess.run(cmd, shell=shell, capture_output=True, text=True)
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return -1, "", str(e)

def test_python_version():
    """测试Python版本"""
    print("1. 测试Python版本")
    code, stdout, stderr = run_command("python --version")
    if code == 0:
        print(f"   ✓ Python版本: {stdout.strip()}")
        return True
    else:
        print(f"   ✗ Python版本检查失败: {stderr}")
        return False

def test_pip_version():
    """测试pip版本"""
    print("\n2. 测试pip版本")
    code, stdout, stderr = run_command("python -m pip --version")
    if code == 0:
        print(f"   ✓ pip版本: {stdout.strip()}")
        return True
    else:
        print(f"   ✗ pip版本检查失败: {stderr}")
        return False

def test_buildozer_cython_installation():
    """测试buildozer和cython安装"""
    print("\n3. 测试buildozer和cython安装")
    
    # 安装指定版本的buildozer和cython
    print("   安装buildozer==1.2.0和cython==0.29.21...")
    code, stdout, stderr = run_command("python -m pip install buildozer==1.2.0 cython==0.29.21")
    if code == 0:
        print("   ✓ buildozer和cython安装成功")
        
        # 检查buildozer版本
        code, stdout, stderr = run_command("python -m buildozer --version")
        if code == 0:
            print(f"   ✓ Buildozer版本: {stdout.strip()}")
        else:
            print(f"   ✗ Buildozer版本检查失败: {stderr}")
            
        # 检查cython版本
        code, stdout, stderr = run_command("python -c 'import Cython; print(Cython.__version__)'", shell=False)
        if code == 0:
            print(f"   ✓ Cython版本: {stdout.strip()}")
        else:
            print(f"   ✗ Cython版本检查失败: {stderr}")
            
        return True
    else:
        print(f"   ✗ buildozer和cython安装失败: {stderr}")
        return False

def test_buildozer_spec():
    """测试buildozer.spec文件"""
    print("\n4. 测试buildozer.spec文件")
    
    spec_path = "buildozer.spec"
    if os.path.exists(spec_path):
        print(f"   ✓ buildozer.spec文件存在")
        
        # 读取spec文件内容
        with open(spec_path, "r") as f:
            content = f.read()
        
        # 检查关键配置
        checks = [
            ("kivy==2.0.0", "Kivy版本配置"),
            ("python3,kivy==2.0.0,opencv-python,numpy,pillow", "依赖配置"),
            ("android.api = 31", "Android API版本"),
            ("android.ndk = 23.1.7779620", "Android NDK版本"),
            ("CAMERA,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE", "权限配置")
        ]
        
        all_checks_passed = True
        for check_str, description in checks:
            if check_str in content:
                print(f"   ✓ {description}正确")
            else:
                print(f"   ✗ {description}检查失败")
                all_checks_passed = False
        
        return all_checks_passed
    else:
        print(f"   ✗ buildozer.spec文件不存在")
        return False

def test_github_workflow():
    """测试GitHub工作流文件"""
    print("\n5. 测试GitHub工作流文件")
    
    workflow_path = ".github/workflows/build-apk-ultimate.yml"
    if os.path.exists(workflow_path):
        print(f"   ✓ GitHub工作流文件存在")
        return True
    else:
        print(f"   ✗ GitHub工作流文件不存在")
        return False

def main():
    """主函数"""
    print("车牌识别应用修复验证测试")
    print("=" * 50)
    
    # 运行所有测试
    tests = [
        test_python_version,
        test_pip_version,
        test_buildozer_cython_installation,
        test_buildozer_spec,
        test_github_workflow
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"测试结果: {passed}/{total} 测试通过")
    
    if passed == total:
        print("\n✅ 所有测试通过！修复方案配置正确。")
        print("\n建议下一步操作:")
        print("1. 将所有修改推送到GitHub仓库")
        print("2. 在GitHub上触发build-apk-ultimate.yml工作流")
        print("3. 等待构建完成并下载APK文件")
        return 0
    else:
        print(f"\n❌ {total - passed} 个测试失败！请检查配置。")
        return 1

if __name__ == "__main__":
    sys.exit(main())