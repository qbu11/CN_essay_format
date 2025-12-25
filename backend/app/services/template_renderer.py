"""
docxtpl模板渲染引擎
负责将结构化JSON数据注入Word模板
"""
from docxtpl import DocxTemplate
from pathlib import Path
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class TemplateRenderer:
    """Word模板渲染器"""

    def __init__(self, template_path: str):
        """
        初始化渲染器

        Args:
            template_path: Word模板文件路径
        """
        self.template_path = Path(template_path)
        if not self.template_path.exists():
            raise FileNotFoundError(f"模板文件不存在: {template_path}")

        self.doc = DocxTemplate(self.template_path)
        logger.info(f"已加载模板: {template_path}")

    def render(self, context: Dict[str, Any], output_path: str) -> str:
        """
        渲染模板并生成Word文档

        Args:
            context: Jinja2上下文数据（字典）
            output_path: 输出文件路径

        Returns:
            生成的文件完整路径
        """
        try:
            # 执行Jinja2渲染
            self.doc.render(context)

            # 保存文件
            output_file = Path(output_path)
            output_file.parent.mkdir(parents=True, exist_ok=True)
            self.doc.save(str(output_file))

            logger.info(f"文档生成成功: {output_path}")
            return str(output_file.absolute())

        except Exception as e:
            logger.error(f"渲染失败: {str(e)}")
            raise

    def validate_context(self, context: Dict[str, Any]) -> bool:
        """
        验证上下文数据是否包含所有必需字段

        Args:
            context: 待验证的上下文数据

        Returns:
            是否有效
        """
        required_keys = ['meta', 'content_tree', 'references']

        for key in required_keys:
            if key not in context:
                logger.warning(f"缺少必需字段: {key}")
                return False

        # 验证meta子字段
        meta_keys = ['title_cn', 'author', 'advisor', 'abstract_zh', 'keywords_zh']
        for key in meta_keys:
            if key not in context['meta']:
                logger.warning(f"缺少meta字段: {key}")
                return False

        return True
