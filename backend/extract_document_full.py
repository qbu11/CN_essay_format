"""
增强的文档解析工具
提取Word文档的文本、表格、图片等完整内容
"""
import sys
from pathlib import Path
from docx import Document
from docx.table import Table
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl
import json

sys.path.insert(0, str(Path(__file__).parent))


def extract_table_data(table):
    """提取表格数据"""
    data = []
    for i, row in enumerate(table.rows):
        row_data = []
        for cell in row.cells:
            row_data.append(cell.text.strip())
        data.append(row_data)
    return data


def extract_document_with_tables(docx_path):
    """提取Word文档的完整内容，包括表格"""
    doc = Document(docx_path)

    result = {
        'elements': [],  # 所有元素（段落和表格）按顺序
        'total_paragraphs': 0,
        'total_tables': 0,
        'styles': set()
    }

    # 遍历文档主体元素
    for element in doc.element.body:
        if isinstance(element, CT_P):
            # 段落
            para = None
            for p in doc.paragraphs:
                if p._element == element:
                    para = p
                    break

            if para and para.text.strip():
                result['elements'].append({
                    'type': 'paragraph',
                    'text': para.text,
                    'style': para.style.name if para.style else 'Normal'
                })
                result['total_paragraphs'] += 1
                if para.style:
                    result['styles'].add(para.style.name)

        elif isinstance(element, CT_Tbl):
            # 表格
            table = None
            for t in doc.tables:
                if t._element == element:
                    table = t
                    break

            if table:
                table_data = extract_table_data(table)
                result['elements'].append({
                    'type': 'table',
                    'rows': len(table.rows),
                    'cols': len(table.columns),
                    'data': table_data
                })
                result['total_tables'] += 1

    result['styles'] = list(result['styles'])
    return result


if __name__ == '__main__':
    # 提取样本文档
    sample_path = '../微博小红书性别议题极化研究.docx'

    print("=" * 60)
    print("增强文档提取工具 - 完整内容提取（包含表格）")
    print("=" * 60)

    print("\n正在提取文档内容...")
    content = extract_document_with_tables(sample_path)

    print(f"\n[OK] 文档统计:")
    print(f"  段落数: {content['total_paragraphs']}")
    print(f"  表格数: {content['total_tables']}")
    print(f"  总元素数: {len(content['elements'])}")
    print(f"  使用的样式: {', '.join(content['styles'])}")

    # 保存到JSON
    output_path = 'tests/sample_document_full.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(content, f, ensure_ascii=False, indent=2)

    print(f"\n[OK] 内容已保存到: {output_path}")

    # 显示前10个元素
    print("\n前10个元素:")
    for i, elem in enumerate(content['elements'][:10], 1):
        if elem['type'] == 'paragraph':
            print(f"  [{i}] 段落 ({elem['style']}) {elem['text'][:60]}...")
        elif elem['type'] == 'table':
            print(f"  [{i}] 表格 ({elem['rows']}行 x {elem['cols']}列)")

    print("\n" + "=" * 60)
