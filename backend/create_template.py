"""
创建符合作业格式规范的Word模板
基于 docs/assinment_format.md 的要求
"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def create_assignment_template():
    """创建作业格式的Word模板"""
    doc = Document()

    # 设置页面边距
    sections = doc.sections
    for section in sections:
        section.page_height = Cm(29.7)  # A4高度
        section.page_width = Cm(21.0)   # A4宽度
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.50)
        section.right_margin = Cm(2.50)

    # 配置样式 - 论文题目
    style_title = doc.styles['Heading 1']
    font_title = style_title.font
    font_title.name = '黑体'
    font_title.size = Pt(22)  # 二号 ≈ 22pt
    font_title.bold = False
    font_title.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    style_title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    style_title.paragraph_format.line_spacing_rule = 1  # 固定值
    style_title.paragraph_format.line_spacing = Pt(22)

    # 配置样式 - 一级标题 (四号宋体加粗)
    style_h2 = doc.styles['Heading 2']
    font_h2 = style_h2.font
    font_h2.name = '宋体'
    font_h2.size = Pt(14)  # 四号 ≈ 14pt
    font_h2.bold = True
    font_h2.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    style_h2.paragraph_format.line_spacing_rule = 1
    style_h2.paragraph_format.line_spacing = Pt(22)

    # 配置样式 - 二级标题 (四号宋体不加粗)
    style_h3 = doc.styles['Heading 3']
    font_h3 = style_h3.font
    font_h3.name = '宋体'
    font_h3.size = Pt(14)  # 四号
    font_h3.bold = False
    font_h3.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    style_h3.paragraph_format.line_spacing_rule = 1
    style_h3.paragraph_format.line_spacing = Pt(22)

    # 配置样式 - 正文 (小四宋体)
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = '宋体'
    font_normal.size = Pt(12)  # 小四 ≈ 12pt
    font_normal.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    style_normal.paragraph_format.line_spacing_rule = 1
    style_normal.paragraph_format.line_spacing = Pt(22)

    # === 添加模板内容 ===

    # 1. 论文题目 (Heading 1, 黑体二号居中)
    title = doc.add_paragraph('{{ meta.title_cn }}', style='Heading 1')

    # 2. 中文摘要
    doc.add_page_break()
    abstract_title = doc.add_paragraph('内容摘要', style='Heading 2')
    abstract_title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    abstract_content = doc.add_paragraph('{{ meta.abstract_zh }}', style='Normal')

    # 关键词
    keywords_para = doc.add_paragraph(style='Normal')
    keywords_para.add_run('关键词：').bold = True
    keywords_para.add_run('{% for kw in meta.keywords_zh %}{{ kw }}{% if not loop.last %}；{% endif %}{% endfor %}')

    # 3. 英文摘要
    doc.add_paragraph()
    abstract_en_title = doc.add_paragraph('Abstract', style='Heading 2')
    abstract_en_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    # 设置英文字体
    for run in abstract_en_title.runs:
        run.font.name = 'Times New Roman'

    abstract_en_content = doc.add_paragraph('{{ meta.abstract_en }}', style='Normal')
    for run in abstract_en_content.runs:
        run.font.name = 'Times New Roman'

    # 英文关键词
    keywords_en_para = doc.add_paragraph(style='Normal')
    kw_en_run = keywords_en_para.add_run('Key Words: ')
    kw_en_run.bold = True
    kw_en_run.font.name = 'Times New Roman'
    kw_content_run = keywords_en_para.add_run('{% for kw in meta.keywords_en %}{{ kw }}{% if not loop.last %}, {% endif %}{% endfor %}')
    kw_content_run.font.name = 'Times New Roman'

    # 4. 目录 (新页)
    doc.add_page_break()
    toc_title = doc.add_paragraph('目  录', style='Heading 2')
    toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph('[目录内容由Word自动生成]', style='Normal')

    # 5. 正文
    doc.add_page_break()
    doc.add_paragraph('{% for chapter in content_tree %}{{ chapter.title }}', style='Heading 2')
    doc.add_paragraph('{{ chapter.content }}', style='Normal')

    # 章节中的表格
    doc.add_paragraph('{% for table in chapter.tables %}', style='Normal')
    doc.add_paragraph('[表格]', style='Normal')
    doc.add_paragraph('{% endfor %}', style='Normal')

    # 二级标题和内容
    doc.add_paragraph('{% for section in chapter.subsections %}{{ section.title }}', style='Heading 3')
    doc.add_paragraph('{{ section.content }}', style='Normal')

    # 小节中的表格
    doc.add_paragraph('{% for table in section.tables %}', style='Normal')
    doc.add_paragraph('[表格]', style='Normal')
    doc.add_paragraph('{% endfor %}{% endfor %}{% endfor %}', style='Normal')

    # 6. 参考文献
    doc.add_page_break()
    ref_title = doc.add_paragraph('参考文献', style='Heading 2')

    doc.add_paragraph('{% for ref in references %}{{ ref.formatted }}{% endfor %}', style='Normal')

    # 保存模板
    template_path = 'templates/template_assignment.docx'
    doc.save(template_path)
    print(f"[OK] 作业格式模板已创建: {template_path}")
    print("\n模板特点:")
    print("  - 页边距: 上下2.54cm, 左右2.50cm")
    print("  - 行距: 固定值22pt")
    print("  - 论文题目: 黑体二号居中")
    print("  - 一级标题: 宋体四号加粗")
    print("  - 二级标题: 宋体四号")
    print("  - 正文: 宋体小四")

    return template_path


if __name__ == '__main__':
    create_assignment_template()
