"""
渲染引擎单元测试
"""
import pytest
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.template_renderer import TemplateRenderer
from app.utils.reference_formatter import ReferenceFormatter


class TestReferenceFormatter:
    """参考文献格式化器测试"""

    def test_pinyin_sorting(self):
        """测试拼音排序"""
        refs = [
            {'author': '张三', 'title': '测试1'},
            {'author': '李四', 'title': '测试2'},
            {'author': '陈五', 'title': '测试3'},
        ]

        formatter = ReferenceFormatter()
        sorted_refs = formatter.sort_by_pinyin(refs)

        # 按拼音：陈(chen) < 李(li) < 张(zhang)
        assert sorted_refs[0]['author'] == '陈五'
        assert sorted_refs[1]['author'] == '李四'
        assert sorted_refs[2]['author'] == '张三'

    def test_gbt7714_book(self):
        """测试专著格式化"""
        ref = {
            'type': 'M',
            'author': '张伟',
            'title': '现代文档处理技术',
            'source': '北京: 清华大学出版社',
            'year': '2023'
        }

        formatter = ReferenceFormatter()
        result = formatter.format_gbt7714(ref)

        assert '张伟' in result
        assert '[M]' in result
        assert '2023' in result

    def test_gbt7714_journal(self):
        """测试期刊格式化"""
        ref = {
            'type': 'J',
            'author': '李娜, 王强',
            'title': '基于Python的文档自动化研究',
            'source': '计算机应用',
            'year': '2024',
            'volume': '44',
            'issue': '3',
            'pages': '123-128'
        }

        formatter = ReferenceFormatter()
        result = formatter.format_gbt7714(ref)

        assert '[J]' in result
        assert '44(3)' in result
        assert '123-128' in result


class TestTemplateRenderer:
    """模板渲染器测试"""

    def test_validate_context(self):
        """测试上下文验证"""
        valid_context = {
            'meta': {
                'title_cn': '测试',
                'author': '张三',
                'advisor': '李四',
                'abstract_zh': '摘要',
                'keywords_zh': ['关键词']
            },
            'content_tree': [],
            'references': []
        }

        template_path = Path(__file__).parent.parent / 'templates' / 'template_mba.docx'
        if not template_path.exists():
            pytest.skip("模板文件不存在")

        renderer = TemplateRenderer(str(template_path))
        assert renderer.validate_context(valid_context) == True

        # 测试缺少字段
        invalid_context = {'meta': {}}
        assert renderer.validate_context(invalid_context) == False

    def test_template_not_found(self):
        """测试模板文件不存在的情况"""
        with pytest.raises(FileNotFoundError):
            TemplateRenderer('nonexistent_template.docx')
