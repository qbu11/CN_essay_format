# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Smart Thesis Formatter (智能学位论文格式化系统)** - An automated document formatting system that transforms academic papers into publication-ready Word documents compliant with Chinese thesis format standards.

**Current Status**: Phase 1 - POC Complete (Preserving Format Version)

## Common Commands

### Environment Setup
```bash
# Windows - Install dependencies
cd backend
python -m pip install -r requirements.txt
```

### Running the Application

#### Complete Workflow
```bash
cd backend

# 1. Extract complete document (with tables)
python extract_document_full.py

# 2. Convert to structured format (preserving 100% original content)
python convert_preserving.py

# 3. Create Word template
python create_template.py

# 4. Generate formatted document
python test_preserving_format.py

# Output: backend/output/thesis_preserving_format.docx
```

### Testing
```bash
# Run tests
pytest tests/ -v --cov=app

# Run specific test
pytest tests/test_renderer.py -v
```

## Architecture Overview

### Three-Layer "Sandwich Architecture"

```
Layer 1: INPUT
  Word/Markdown (source document)
        ↓
Layer 2: UNDERSTANDING
  extract_document_full.py: Extracts text + tables + structure
        ↓
  convert_preserving.py: Converts to structured JSON
        ↓
  {
    "meta": {...},           # AI-generated metadata only
    "content_tree": [...],   # Original content preserved
    "references": [...]      # Original format preserved
  }
        ↓
Layer 3: RENDERING
  create_template.py: Creates Word template with format specs
        ↓
  TemplateRenderer: Injects data using docxtpl + Jinja2
        ↓
OUTPUT: Formatted .docx (100% content fidelity)
```

### Core Technology Stack
- **Document Processing**: `docxtpl==0.20.2` (Jinja2-based template injection)
- **Document Reading**: `python-docx==1.2.0`
- **Template Engine**: `Jinja2==3.1.6`
- **Chinese Text Processing**: `pypinyin==0.55.0` (for reference sorting)
- **AI Integration**: `openai==1.109.1` (DeepSeek API for metadata generation only)
- **Testing**: `pytest==8.4.2`, `pytest-cov==7.0.0`

### Key Design Principles

1. **Content Fidelity**:
   - 100% preservation of original document content
   - No AI modification or summarization of body text
   - AI only generates metadata (abstract, keywords)
   - All tables and structure preserved

2. **Template-First Approach**:
   - NO hardcoded styling in Python code
   - All formatting pre-configured in Word template
   - Python only injects data via Jinja2 placeholders

3. **No Blank Lines**:
   - Content concatenation uses single `\n` instead of `\n\n`
   - Template loops optimized to avoid empty paragraphs

4. **Chinese-First**:
   - Full UTF-8 support with Windows console encoding handling
   - Pinyin sorting for bibliographies
   - GB/T 7714 reference formatting standard

## Core Components

### 1. extract_document_full.py
Extracts complete document content including tables.

**Key Features**:
- Extracts both paragraphs (`CT_P`) and tables (`CT_Tbl`)
- Preserves original order of all elements
- Captures table structure (rows, columns, cell data)

**Output**: `tests/sample_document_full.json`

### 2. convert_preserving.py
Converts to structured format while preserving 100% original content.

**Key Features**:
- Only uses AI for metadata generation (abstract, keywords)
- Preserves original chapter/section structure
- Embeds table data in content tree
- No content modification or summarization

**Output**: `tests/converted_preserving.json`

### 3. TemplateRenderer (`app/services/template_renderer.py`)
Main rendering engine that injects JSON data into Word templates.

**Key Methods**:
- `__init__(template_path)` - Loads .docx template
- `render(context, output_path)` - Injects data and generates output
- `validate_context(context)` - Validates required fields

**Usage**:
```python
from app.services.template_renderer import TemplateRenderer

renderer = TemplateRenderer('templates/template_assignment.docx')
renderer.render(context_data, 'output/result.docx')
```

### 4. ReferenceFormatter (`app/utils/reference_formatter.py`)
Formats bibliographies according to GB/T 7714 Chinese standard.

**Key Methods**:
- `sort_by_pinyin(references)` - Sorts by author's pinyin
- `format_gbt7714(ref)` - Formats single reference by type (M/J/D)

### 5. create_template.py
Creates Word template conforming to assignment format specification.

**Key Features**:
- Page margins: top/bottom 2.54cm, left/right 2.50cm
- Line spacing: fixed 22pt throughout
- Pre-configured styles for all heading levels
- Jinja2 placeholders for dynamic content

## Data Structure

The system uses this standardized JSON structure:

```json
{
  "meta": {
    "title_cn": "论文标题",
    "title_en": "THESIS TITLE",
    "author": "作者",
    "abstract_zh": "中文摘要（AI生成）",
    "keywords_zh": ["关键词1", "关键词2"],
    "abstract_en": "English abstract (AI generated)",
    "keywords_en": ["keyword1", "keyword2"]
  },
  "content_tree": [
    {
      "level": 1,
      "title": "第一章 绪论",
      "content": "原文内容（100%保留）",
      "tables": [
        [["单元格1", "单元格2"], ["单元格3", "单元格4"]]
      ],
      "subsections": [
        {
          "level": 2,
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
      "original_text": "原始参考文献文本",
      "formatted": "[1] 格式化后的文献"
    }
  ]
}
```

## Word Template Requirements

**PRIMARY FORMAT SPECIFICATION**: Use `docs/assinment_format.md` for all formatting rules.

### Page Layout (页面设置)
- **Paper Size**: A4, single-sided
- **Margins**: Top/Bottom 2.54cm, Left/Right 2.50cm
- **Line Spacing**: Fixed value **22pt** (entire document)

### Pre-configured Styles

| Content | Font | Size | Bold | Alignment |
|---------|------|------|------|-----------|
| Thesis Title | 黑体 | 二号 (22pt) | No | Center |
| 一级标题 (H1) | 宋体 | 四号 (14pt) | **Yes** | - |
| 二级标题 (H2) | 宋体 | 四号 (14pt) | No | Fixed 22pt |
| Body Text | 宋体 | 小四 (12pt) | No | Fixed 22pt |
| "内容摘要" Title | 宋体 | 三号 (16pt) | **Yes** | Center |
| English Content | Times New Roman | 小四 (12pt) | No | - |

### Jinja2 Placeholders
- `{{ meta.title_cn }}` - Thesis title
- `{% for chapter in content_tree %}...{% endfor %}` - Loop chapters
- `{{ chapter.content }}` - Chapter body (original text)
- `{% for table in chapter.tables %}...{% endfor %}` - Loop tables

## File Structure

```
essay_format/
├── backend/
│   ├── app/
│   │   ├── services/
│   │   │   └── template_renderer.py    # Core rendering engine
│   │   └── utils/
│   │       └── reference_formatter.py  # GB/T 7714 formatter
│   ├── tests/
│   │   ├── sample_document_full.json   # Extracted document (with tables)
│   │   ├── converted_preserving.json   # Structured format (preserving)
│   │   └── test_renderer.py            # Unit tests
│   ├── templates/
│   │   └── template_assignment.docx    # Word template
│   ├── output/
│   │   └── thesis_preserving_format.docx  # Final output
│   ├── extract_document_full.py        # Step 1: Extract document
│   ├── convert_preserving.py           # Step 2: Convert to JSON
│   ├── create_template.py              # Step 3: Create template
│   ├── test_preserving_format.py       # Step 4: Test workflow
│   ├── requirements.txt                # Dependencies
│   └── .env                            # API keys (DeepSeek)
├── docs/
│   ├── PRD.md                          # Product requirements
│   └── assinment_format.md             # Format specification
├── CLAUDE.md                           # This file
├── README.md                           # Project README
├── cleanup_project.py                  # Project cleanup tool
└── 微博小红书性别议题极化研究.docx   # Sample source document
```

## Key Improvements (Preserving Format Version)

### Problem Fixes
1. **No Excessive Blank Lines**: Content concatenation optimized
2. **Table Preservation**: Full table extraction and rendering
3. **Content Fidelity**: 100% original text preserved, AI only for metadata

### Test Results
- ✅ 9 chapters extracted
- ✅ 4 tables preserved
- ✅ 74 paragraphs (100% original content)
- ✅ 45.95 KB output document
- ✅ No excessive blank lines
- ✅ Format compliant with assignment specification

## Development Roadmap

### Phase 1 - POC ✅ COMPLETE
- [x] Document extraction (with tables)
- [x] Content-preserving conversion
- [x] Template renderer implementation
- [x] Reference formatter implementation
- [x] Format specification compliance
- [x] Complete workflow validation

### Phase 2 - Backend & AI Integration (Planned)
- [ ] Build FastAPI framework
- [ ] Implement Celery task queue
- [ ] Enhance AI integration (better metadata generation)
- [ ] Handle multiple document formats (PDF, LaTeX)

### Phase 3 - Frontend Development (Planned)
- [ ] Uni-app interface (Web + WeChat Mini Program)
- [ ] API integration
- [ ] Cloud deployment

## Important Conventions

### UTF-8 Encoding (Windows)
All scripts include Windows UTF-8 console handling:
```python
if sys.platform == 'win32':
    os.system('chcp 65001 > nul')
```

### File Paths
Use `pathlib.Path` for cross-platform compatibility:
```python
from pathlib import Path
template_path = Path('templates/template_assignment.docx')
```

### Error Handling
- Template not found: Gracefully exits with clear error
- Context validation failure: Prints missing fields
- Always validate context before rendering

## DeepSeek API Configuration

Create `backend/.env` file:
```env
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com
```

**API Usage**: Only for generating metadata (abstract, keywords), not for modifying document content.

## Documentation References

- **PRD**: `docs/PRD.md` - Complete product requirements document
- **Format Specs**: `docs/assinment_format.md` - Assignment formatting rules
- **Project README**: Root `README.md` and `backend/README.md`

## GitHub Repository
https://github.com/qbu11/CN_essay_format

---

## Quick Start for New Developers

1. Install dependencies: `pip install -r backend/requirements.txt`
2. Set up `.env` file with DeepSeek API key
3. Run complete workflow:
   ```bash
   cd backend
   python extract_document_full.py
   python convert_preserving.py
   python create_template.py
   python test_preserving_format.py
   ```
4. Check output: `backend/output/thesis_preserving_format.docx`
