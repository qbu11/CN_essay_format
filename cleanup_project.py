"""
项目清理脚本
删除旧版本和不必要的文件，保留核心功能
"""
import os
import sys
import shutil
from pathlib import Path

# Windows UTF-8 encoding fix
if sys.platform == 'win32':
    os.system('chcp 65001 > nul')

# 定义要删除的文件和目录
FILES_TO_REMOVE = [
    # 旧版本脚本
    'backend/extract_sample.py',
    'backend/convert_with_ai.py',
    'backend/poc_demo.py',
    'backend/test_assignment_format.py',

    # 冗余的增强渲染器（未使用）
    'backend/app/services/enhanced_renderer.py',

    # 旧版本测试数据
    'backend/tests/mock_data.json',
    'backend/tests/sample_document_content.json',
    'backend/tests/converted_sample.json',

    # 旧版本文档
    'backend/tests/SAMPLE_ANALYSIS.md',
    'STAGE1_TEST_REPORT.md',
    'docs/Essay_format.md',  # 使用 assinment_format.md 替代
    'cozy-mapping-emerson.md',

    # 旧版本输出
    'backend/output/thesis_assignment_format.docx',

    # 临时文件
    'backend/output/~$esis_assignment_format.docx',
    'backend/output/~$esis_preserving_format.docx',
    'backend/.coverage',
    'Deepseek_key.env',  # 已有 backend/.env
]

# 定义要保留的核心文件
KEEP_FILES = {
    # 核心脚本
    'backend/extract_document_full.py',
    'backend/convert_preserving.py',
    'backend/create_template.py',
    'backend/test_preserving_format.py',

    # 核心模块
    'backend/app/services/template_renderer.py',
    'backend/app/utils/reference_formatter.py',

    # 配置
    'backend/.env',
    'backend/.env.example',
    'backend/requirements.txt',
    '.gitignore',

    # 文档
    'README.md',
    'CLAUDE.md',
    'backend/README.md',
    'docs/PRD.md',
    'docs/assinment_format.md',
    'PRESERVING_FIX_REPORT.md',

    # 最新数据
    'backend/tests/sample_document_full.json',
    'backend/tests/converted_preserving.json',

    # 模板和输出
    'backend/templates/template_assignment.docx',
    'backend/output/thesis_preserving_format.docx',

    # 测试
    'backend/tests/test_renderer.py',

    # 源文档
    '微博小红书性别议题极化研究.docx',
}


def cleanup_project():
    """执行项目清理"""
    base_dir = Path(__file__).parent

    print("=" * 70)
    print("项目清理工具")
    print("=" * 70)

    removed_count = 0
    not_found_count = 0

    print("\n[开始清理] 删除不必要的文件...")

    for file_path in FILES_TO_REMOVE:
        full_path = base_dir / file_path

        if full_path.exists():
            try:
                if full_path.is_file():
                    full_path.unlink()
                    print(f"  [OK] 已删除: {file_path}")
                    removed_count += 1
                elif full_path.is_dir():
                    shutil.rmtree(full_path)
                    print(f"  [OK] 已删除目录: {file_path}")
                    removed_count += 1
            except Exception as e:
                print(f"  [ERROR] 删除失败 {file_path}: {e}")
        else:
            not_found_count += 1

    print(f"\n[完成] 共删除 {removed_count} 个文件/目录")
    if not_found_count > 0:
        print(f"[INFO] {not_found_count} 个文件不存在（可能已被删除）")

    # 验证保留的核心文件
    print("\n[验证] 检查核心文件...")
    missing_files = []
    for file_path in KEEP_FILES:
        full_path = base_dir / file_path
        if not full_path.exists():
            missing_files.append(file_path)

    if missing_files:
        print(f"[WARNING] 以下核心文件缺失:")
        for file_path in missing_files:
            print(f"  - {file_path}")
    else:
        print(f"[OK] 所有 {len(KEEP_FILES)} 个核心文件都存在")

    # 显示清理后的项目结构
    print("\n" + "=" * 70)
    print("清理后的项目结构")
    print("=" * 70)
    print_directory_tree(base_dir)

    print("\n" + "=" * 70)
    print("清理完成！")
    print("=" * 70)


def print_directory_tree(path, prefix="", max_depth=3, current_depth=0):
    """打印目录树"""
    if current_depth >= max_depth:
        return

    # 忽略的目录
    ignore_dirs = {'.git', '__pycache__', 'venv', '.pytest_cache', 'node_modules', '.vscode'}

    try:
        items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name))
    except PermissionError:
        return

    for i, item in enumerate(items):
        if item.name in ignore_dirs or item.name.startswith('.') and item.name not in {'.env', '.gitignore'}:
            continue

        is_last = i == len(items) - 1
        current_prefix = "└── " if is_last else "├── "
        print(f"{prefix}{current_prefix}{item.name}")

        if item.is_dir():
            next_prefix = prefix + ("    " if is_last else "│   ")
            print_directory_tree(item, next_prefix, max_depth, current_depth + 1)


if __name__ == '__main__':
    # 确认清理
    print("即将删除以下文件:")
    print("-" * 70)
    for f in FILES_TO_REMOVE:
        print(f"  - {f}")
    print("-" * 70)

    response = input("\n确认清理？(yes/no): ")
    if response.lower() in ['yes', 'y']:
        cleanup_project()
    else:
        print("清理已取消")
