"""
参考文献格式化工具
按照GB/T 7714标准格式化参考文献，并按拼音排序
"""
from pypinyin import lazy_pinyin
from typing import List, Dict
import re


class ReferenceFormatter:
    """参考文献格式化器"""

    @staticmethod
    def sort_by_pinyin(references: List[Dict]) -> List[Dict]:
        """
        按作者姓名的拼音首字母排序

        Args:
            references: 参考文献列表，每项包含author字段

        Returns:
            排序后的列表
        """
        def get_pinyin_key(ref: Dict) -> str:
            author = ref.get('author', '').strip()
            # 提取第一作者（处理"张三, 李四"的情况）
            first_author = re.split(r'[,，]', author)[0].strip()
            # 转换为拼音
            return ''.join(lazy_pinyin(first_author))

        return sorted(references, key=get_pinyin_key)

    @staticmethod
    def format_gbt7714(ref: Dict) -> str:
        """
        按GB/T 7714格式化单条参考文献

        Args:
            ref: 包含type, author, title, source, year等字段的字典

        Returns:
            格式化后的字符串
        """
        ref_type = ref.get('type', 'M')  # M=专著, J=期刊, D=学位论文
        author = ref.get('author', '')
        title = ref.get('title', '')
        source = ref.get('source', '')
        year = ref.get('year', '')

        if ref_type == 'M':  # 专著
            return f"{author}. {title}[M]. {source}, {year}."
        elif ref_type == 'J':  # 期刊
            volume = ref.get('volume', '')
            issue = ref.get('issue', '')
            pages = ref.get('pages', '')
            return f"{author}. {title}[J]. {source}, {year}, {volume}({issue}): {pages}."
        elif ref_type == 'D':  # 学位论文
            return f"{author}. {title}[D]. {source}, {year}."
        else:
            return f"{author}. {title}. {source}, {year}."
