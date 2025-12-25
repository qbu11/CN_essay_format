"""
保真格式测试
- 提取完整文档（包含表格）
- 保留100%原文内容
- 只用AI生成元数据
- 渲染为Word（无多余空行）
"""
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app.services.template_renderer import TemplateRenderer
from app.utils.reference_formatter import ReferenceFormatter


def test_preserving_format():
    """测试保真格式转换"""
    print("=" * 70)
    print("保真格式转换测试")
    print("保留原文 + 表格 + 无空行")
    print("=" * 70)

    # 1. 检查转换后的数据
    print("\n[步骤1] 加载保真转换数据...")
    converted_file = 'tests/converted_preserving.json'

    if not Path(converted_file).exists():
        print(f"[ERROR] 转换数据不存在: {converted_file}")
        print("请先运行以下命令:")
        print("  1. python extract_document_full.py")
        print("  2. python convert_preserving.py")
        return

    with open(converted_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    print(f"[OK] 数据加载成功")
    print(f"  标题: {data['meta']['title_cn']}")
    print(f"  章节数: {len(data['content_tree'])}")
    print(f"  参考文献数: {len(data['references'])}")

    # 统计表格
    total_tables = 0
    for ch in data['content_tree']:
        total_tables += len(ch.get('tables', []))
        for sec in ch.get('subsections', []):
            total_tables += len(sec.get('tables', []))
    print(f"  表格数: {total_tables}")

    # 2. 渲染Word模板
    print("\n[步骤2] 渲染Word模板...")
    template_path = 'templates/template_assignment.docx'

    if not Path(template_path).exists():
        print(f"[ERROR] 模板文件不存在: {template_path}")
        print("请先运行: python create_template.py")
        return

    try:
        renderer = TemplateRenderer(template_path)

        # 验证数据
        if not renderer.validate_context(data):
            print("[WARNING] 数据验证失败，但继续渲染...")

        # 生成文档
        output_path = 'output/thesis_preserving_format.docx'
        result_path = renderer.render(data, output_path)

        print(f"[OK] 文档渲染成功！")
        print(f"  输出路径: {result_path}")

    except Exception as e:
        print(f"[ERROR] 渲染失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return

    # 3. 验证输出
    print("\n[步骤3] 验证输出文件...")
    output_file = Path(output_path)
    if output_file.exists():
        file_size = output_file.stat().st_size / 1024
        print(f"[OK] 文件已生成")
        print(f"  大小: {file_size:.2f} KB")
        print(f"  路径: {output_file.absolute()}")

        print("\n" + "=" * 70)
        print("请检查以下项目:")
        print("=" * 70)
        print("□ 原文内容完整保留（无篡改）")
        print("□ 表格正常显示")
        print("□ 无多余空行")
        print("□ 格式符合作业规范（22pt行距等）")
        print("□ 参考文献保留原格式")

    else:
        print("[ERROR] 输出文件未找到")

    print("\n" + "=" * 70)
    print("测试完成！")
    print("=" * 70)


if __name__ == '__main__':
    test_preserving_format()
