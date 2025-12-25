# 智能学位论文格式化系统 - 后端

基于Python + docxtpl的自动化论文格式化工具，支持将学术文档转换为符合中文格式规范的Word文档。

## 🎯 核心特性

- ✅ **100%内容保真** - 完整保留原文档内容，不做任何修改
- ✅ **表格支持** - 完整提取和渲染Word表格
- ✅ **智能元数据生成** - 使用DeepSeek AI生成摘要和关键词
- ✅ **GB/T 7714参考文献** - 自动格式化和拼音排序
- ✅ **无空行问题** - 优化的内容拼接逻辑

## 🚀 快速开始

### 1. 环境准备

```bash
# 安装依赖
pip install -r requirements.txt
```

### 2. 配置API密钥

创建 `.env` 文件：

```env
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com
```

### 3. 运行完整工作流

```bash
# 步骤1: 提取完整文档（包含表格）
python extract_document_full.py

# 步骤2: 保真转换（AI仅生成元数据）
python convert_preserving.py

# 步骤3: 创建Word模板
python create_template.py

# 步骤4: 生成格式化文档
python test_preserving_format.py

# 输出文件: output/thesis_preserving_format.docx
```

## 📁 项目结构

```
backend/
├── app/
│   ├── services/
│   │   └── template_renderer.py      # 模板渲染引擎
│   └── utils/
│       └── reference_formatter.py    # 参考文献格式化（GB/T 7714）
├── tests/
│   ├── sample_document_full.json     # 提取的完整文档（含表格）
│   ├── converted_preserving.json     # 转换后的结构化数据
│   └── test_renderer.py              # 单元测试
├── templates/
│   └── template_assignment.docx      # Word模板
├── output/
│   └── thesis_preserving_format.docx # 最终输出文档
├── extract_document_full.py          # 步骤1: 文档提取
├── convert_preserving.py             # 步骤2: 数据转换
├── create_template.py                # 步骤3: 模板创建
├── test_preserving_format.py         # 步骤4: 格式化测试
├── requirements.txt                  # Python依赖
└── .env                              # API配置（需自行创建）
```

## 🔧 核心组件详解

### 1. 文档提取 (`extract_document_full.py`)

提取Word文档的完整内容，包括段落和表格。

**关键功能**：
- 使用 `CT_P` 提取段落
- 使用 `CT_Tbl` 提取表格
- 保留原始顺序

**输出**：`tests/sample_document_full.json`

**示例**：
```bash
python extract_document_full.py
# 输出: 提取了74个段落和4个表格
```

### 2. 保真转换 (`convert_preserving.py`)

将提取的内容转换为结构化格式，100%保留原文。

**关键功能**：
- AI仅生成元数据（摘要、关键词）
- 原文内容不做任何修改
- 嵌入表格数据到内容树

**输出**：`tests/converted_preserving.json`

**示例**：
```bash
python convert_preserving.py
# AI生成中英文摘要和关键词
# 提取9个章节，保留所有表格
```

### 3. 模板渲染器 (`app/services/template_renderer.py`)

基于docxtpl的模板渲染引擎。

**使用方法**：
```python
from app.services.template_renderer import TemplateRenderer

renderer = TemplateRenderer('templates/template_assignment.docx')
renderer.render(context_data, 'output/result.docx')
```

**关键方法**：
- `render(context, output_path)` - 渲染并生成文档
- `validate_context(context)` - 验证数据完整性

### 4. 参考文献格式化 (`app/utils/reference_formatter.py`)

按GB/T 7714标准格式化参考文献。

**使用方法**：
```python
from app.utils.reference_formatter import ReferenceFormatter

formatter = ReferenceFormatter()
sorted_refs = formatter.sort_by_pinyin(references)  # 按拼音排序
formatted = formatter.format_gbt7714(ref_data)      # 格式化单条
```

**支持类型**：
- `M` - 专著
- `J` - 期刊
- `D` - 学位论文

### 5. 模板创建 (`create_template.py`)

自动创建符合格式规范的Word模板。

**关键特性**：
- 页边距：上下2.54cm，左右2.50cm
- 行距：固定值22pt
- 预配置样式（黑体、宋体、Times New Roman）
- Jinja2占位符

**示例**：
```bash
python create_template.py
# 生成: templates/template_assignment.docx
```

## 📊 数据结构

系统使用的JSON数据结构：

```json
{
  "meta": {
    "title_cn": "论文标题",
    "author": "作者",
    "abstract_zh": "中文摘要（AI生成）",
    "keywords_zh": ["关键词1", "关键词2"],
    "abstract_en": "English abstract (AI)",
    "keywords_en": ["keyword1", "keyword2"]
  },
  "content_tree": [
    {
      "title": "第一章 绪论",
      "content": "原文内容（100%保留）",
      "tables": [[["行1列1", "行1列2"]]],
      "subsections": [
        {
          "title": "1.1 研究背景",
          "content": "原文内容",
          "tables": []
        }
      ]
    }
  ],
  "references": [
    {
      "type": "M",
      "original_text": "原始参考文献",
      "formatted": "[1] 格式化后"
    }
  ]
}
```

## 🧪 测试

### 运行所有测试

```bash
pytest tests/ -v --cov=app
```

### 运行单个测试

```bash
pytest tests/test_renderer.py::TestReferenceFormatter::test_pinyin_sorting -v
```

### 查看测试覆盖率

```bash
pytest tests/ --cov=app --cov-report=html
open htmlcov/index.html  # 查看HTML报告
```

## 🛠️ 技术栈

### 核心依赖

| 包名 | 版本 | 用途 |
|------|------|------|
| docxtpl | 0.20.2 | Word模板引擎 |
| python-docx | 1.2.0 | Word文档读写 |
| jinja2 | 3.1.6 | 模板语法 |
| pypinyin | 0.55.0 | 中文拼音转换 |
| openai | 1.109.1 | DeepSeek API |
| python-dotenv | 1.1.1 | 环境变量管理 |
| pytest | 8.4.2 | 单元测试 |
| pytest-cov | 7.0.0 | 测试覆盖率 |

## 🎨 格式规范

遵循 `docs/assinment_format.md` 定义的作业格式规范：

### 页面设置
- **纸张**: A4（21cm × 29.7cm）
- **页边距**: 上下2.54cm，左右2.50cm
- **行距**: 固定值22pt

### 字体样式

| 内容 | 字体 | 字号 | 加粗 |
|------|------|------|------|
| 论文题目 | 黑体 | 二号 (22pt) | 否 |
| 一级标题 | 宋体 | 四号 (14pt) | **是** |
| 二级标题 | 宋体 | 四号 (14pt) | 否 |
| 正文 | 宋体 | 小四 (12pt) | 否 |
| 英文内容 | Times New Roman | 小四 (12pt) | 否 |

## 🔍 开发进度

### ✅ 阶段1 - POC完成
- [x] 文档提取（支持表格）
- [x] 内容保真转换
- [x] 模板渲染实现
- [x] 参考文献格式化
- [x] 格式规范遵循
- [x] 完整工作流验证

### 📋 阶段2 - 后端集成（计划）
- [ ] FastAPI框架搭建
- [ ] Celery任务队列
- [ ] Redis缓存
- [ ] 增强AI集成

### 📋 阶段3 - 前端开发（计划）
- [ ] Uni-app界面
- [ ] API对接
- [ ] 云端部署

## 💡 使用技巧

### 1. 处理自己的文档

将Word文档放在项目根目录，然后：

```bash
# 修改 extract_document_full.py 中的文件路径
sample_path = '../你的文档.docx'

# 运行完整流程
python extract_document_full.py
python convert_preserving.py
python create_template.py
python test_preserving_format.py
```

### 2. 调整格式规范

修改 `create_template.py` 中的样式设置：

```python
# 修改字体
font_normal.name = '宋体'
font_normal.size = Pt(12)  # 小四

# 修改行距
style_normal.paragraph_format.line_spacing = Pt(22)  # 固定22pt
```

### 3. 自定义AI生成内容

修改 `convert_preserving.py` 中的prompt：

```python
prompt = f"""
你是学术文档分析专家...
[根据需求自定义prompt]
"""
```

## ⚠️ 注意事项

1. **API密钥安全**: 不要将 `.env` 文件提交到Git
2. **Word兼容性**: 生成的文档在Office 2016+和WPS中兼容最佳
3. **中文编码**: Windows系统已自动处理UTF-8编码
4. **表格渲染**: 当前版本表格以占位符形式存在，未来版本将实际渲染

## 🐛 常见问题

### Q: 为什么生成的文档有乱码？
**A**: Windows系统需要UTF-8编码支持，脚本已自动处理。如仍有问题，检查系统区域设置。

### Q: API调用失败怎么办？
**A**: 检查 `.env` 文件中的API密钥是否正确，确认网络连接正常。

### Q: 如何修改模板样式？
**A**: 修改 `create_template.py` 中的字体和格式设置，然后重新运行 `python create_template.py`。

### Q: 表格为什么没有渲染？
**A**: 当前版本以占位符显示表格位置，完整的表格渲染功能将在后续版本中实现。

## 📚 相关文档

- [CLAUDE.md](../CLAUDE.md) - AI编码指南
- [docs/PRD.md](../docs/PRD.md) - 产品需求文档
- [docs/assinment_format.md](../docs/assinment_format.md) - 格式规范

## 🔗 相关链接

- **GitHub**: https://github.com/qbu11/CN_essay_format
- **docxtpl文档**: https://docxtpl.readthedocs.io/
- **python-docx文档**: https://python-docx.readthedocs.io/

---

**最后更新**: 2025-12-25
**当前版本**: Phase 1 POC - Preserving Format Version
