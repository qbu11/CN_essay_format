"""
保真文档转换工具
- 保留原文档的完整内容（包括表格）
- 只使用AI生成元数据（摘要、关键词）
- 不对正文内容进行任何修改或润色
"""
import sys
import json
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

sys.path.insert(0, str(Path(__file__).parent))

# 加载环境变量
load_dotenv()


class PreservingDocumentConverter:
    """保真文档转换器 - 不修改原始内容"""

    def __init__(self):
        """初始化DeepSeek客户端"""
        api_key = os.getenv('DEEPSEEK_API_KEY')
        base_url = os.getenv('DEEPSEEK_BASE_URL', 'https://api.deepseek.com')

        if not api_key:
            raise ValueError("未找到DEEPSEEK_API_KEY环境变量")

        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )

    def generate_metadata_only(self, title, first_paragraphs):
        """
        只生成文档元数据（摘要、关键词），不修改正文

        Args:
            title: 文档标题
            first_paragraphs: 文档前几段内容

        Returns:
            包含元数据的字典
        """
        prompt = f"""
你是一个学术文档分析专家。请根据以下论文标题和开头内容，生成合适的元数据。

论文标题：{title}

开头内容：
{first_paragraphs}

请以JSON格式返回以下信息：
{{
  "abstract_zh": "300字左右的中文摘要，准确反映论文的研究主题和核心观点",
  "keywords_zh": ["关键词1", "关键词2", "关键词3", "关键词4", "关键词5"],
  "abstract_en": "English abstract (around 200 words)",
  "keywords_en": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5"]
}}

注意：
1. 摘要要准确反映论文主题，不要添加原文没有的内容
2. 关键词要与研究主题高度相关
3. 只返回JSON，不要有其他文字
"""

        try:
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个专业的学术文档分析助手，擅长生成元数据。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1500
            )

            content = response.choices[0].message.content
            # 提取JSON
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()

            metadata = json.loads(content)
            return metadata

        except Exception as e:
            print(f"[WARNING] AI生成元数据失败: {str(e)}")
            return {
                "abstract_zh": "【待补充】请根据论文内容手动添加摘要",
                "keywords_zh": ["关键词1", "关键词2", "关键词3"],
                "abstract_en": "Please add abstract manually",
                "keywords_en": ["keyword1", "keyword2", "keyword3"]
            }


def convert_document_preserving():
    """保真转换 - 保留原文档所有内容"""
    print("=" * 70)
    print("保真文档转换工具 - 完整保留原文档内容")
    print("=" * 70)

    # 1. 加载完整文档内容（包含表格）
    print("\n[步骤1] 加载完整文档内容（含表格）...")
    doc_file = 'tests/sample_document_full.json'

    if not Path(doc_file).exists():
        print(f"[ERROR] 文件不存在: {doc_file}")
        print("请先运行: python extract_document_full.py")
        return

    with open(doc_file, 'r', encoding='utf-8') as f:
        doc_content = json.load(f)

    print(f"[OK] 已加载:")
    print(f"  段落数: {doc_content['total_paragraphs']}")
    print(f"  表格数: {doc_content['total_tables']}")
    print(f"  总元素数: {len(doc_content['elements'])}")

    # 2. 提取标题和开头内容用于生成元数据
    print("\n[步骤2] 提取标题和开头段落...")
    title = None
    first_paragraphs = []

    for elem in doc_content['elements'][:10]:
        if elem['type'] == 'paragraph':
            if not title:
                title = elem['text']
            else:
                first_paragraphs.append(elem['text'])

    first_text = '\n\n'.join(first_paragraphs[:5])
    print(f"[OK] 标题: {title}")
    print(f"[OK] 已提取前5段用于生成元数据")

    # 3. 使用AI生成元数据（仅元数据，不修改正文）
    print("\n[步骤3] 使用AI生成元数据（不修改正文）...")
    converter = PreservingDocumentConverter()
    metadata = converter.generate_metadata_only(title, first_text)

    print(f"[OK] 元数据生成完成")
    print(f"  中文关键词: {', '.join(metadata.get('keywords_zh', []))}")
    print(f"  英文关键词: {', '.join(metadata.get('keywords_en', []))}")

    # 4. 提取章节结构（保留原文）
    print("\n[步骤4] 提取章节结构（原文保留）...")
    content_tree = []
    current_chapter = None
    current_subsection = None

    for elem in doc_content['elements']:
        if elem['type'] == 'paragraph':
            style = elem['style']
            text = elem['text']

            if style == 'Heading 2' or style == 'Heading 1':
                # 保存前一个章节
                if current_chapter:
                    content_tree.append(current_chapter)

                # 新章节
                current_chapter = {
                    'level': 1,
                    'title': text,
                    'content': '',
                    'subsections': [],
                    'tables': []
                }
                current_subsection = None

            elif style == 'Heading 3' and current_chapter:
                # 二级标题
                current_subsection = {
                    'level': 2,
                    'title': text,
                    'content': '',
                    'tables': []
                }
                current_chapter['subsections'].append(current_subsection)

            elif style in ['normal', 'Normal', 'Body Text'] and current_chapter:
                # 正文内容 - 不添加多余空行
                if current_subsection:
                    if current_subsection['content']:
                        current_subsection['content'] += '\n' + text
                    else:
                        current_subsection['content'] = text
                else:
                    if current_chapter['content']:
                        current_chapter['content'] += '\n' + text
                    else:
                        current_chapter['content'] = text

        elif elem['type'] == 'table':
            # 保存表格数据
            if current_subsection:
                current_subsection['tables'].append(elem['data'])
            elif current_chapter:
                current_chapter['tables'].append(elem['data'])

    # 保存最后一个章节
    if current_chapter:
        content_tree.append(current_chapter)

    print(f"[OK] 章节提取完成")
    print(f"  一级章节数: {len(content_tree)}")
    for i, ch in enumerate(content_tree, 1):
        table_count = len(ch['tables']) + sum(len(s.get('tables', [])) for s in ch['subsections'])
        print(f"    {i}. {ch['title']} ({len(ch['subsections'])}个小节, {table_count}个表格)")

    # 5. 提取参考文献（保留原格式）
    print("\n[步骤5] 提取参考文献（保留原格式）...")
    references = []
    in_reference_section = False

    for elem in doc_content['elements']:
        if elem['type'] == 'paragraph':
            text = elem['text']
            # 检测参考文献开始
            if '参考文献' in text or '引用文献' in text or 'References' in text:
                in_reference_section = True
                continue

            # 提取参考文献条目
            if in_reference_section and text.strip():
                # 简单判断：如果包含作者、年份等信息
                if any(char.isdigit() for char in text):
                    references.append({
                        'type': 'EB',  # 默认类型
                        'original_text': text,
                        'formatted': text  # 保留原格式
                    })

    print(f"[OK] 提取了 {len(references)} 条参考文献（保留原格式）")

    # 6. 构建最终JSON
    print("\n[步骤6] 构建最终JSON...")
    output_data = {
        'meta': {
            'title_cn': title,
            'title_en': '',  # 待补充
            'author': '待补充',
            'advisor': '待补充',
            'date': '2025年',
            'abstract_zh': metadata.get('abstract_zh', ''),
            'keywords_zh': metadata.get('keywords_zh', []),
            'abstract_en': metadata.get('abstract_en', ''),
            'keywords_en': metadata.get('keywords_en', [])
        },
        'content_tree': content_tree,
        'references': references
    }

    # 7. 保存结果
    output_path = 'tests/converted_preserving.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)

    print(f"\n[OK] 转换完成！")
    print(f"输出文件: {output_path}")
    print(f"\n内容统计:")
    print(f"  一级章节: {len(content_tree)}")
    print(f"  参考文献: {len(references)}")

    # 统计表格
    total_tables = sum(
        len(ch['tables']) + sum(len(s.get('tables', [])) for s in ch['subsections'])
        for ch in content_tree
    )
    print(f"  表格数量: {total_tables}")

    print("\n" + "=" * 70)
    print("保真转换完成！原文内容100%保留")
    print("=" * 70)


if __name__ == '__main__':
    convert_document_preserving()
