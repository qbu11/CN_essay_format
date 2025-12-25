# 智能学位论文格式化系统

[![GitHub](https://img.shields.io/badge/GitHub-qbu11%2FCN__essay__format-blue)](https://github.com/qbu11/CN_essay_format)

一个基于AI和模板引擎的自动化论文格式化工具，能够将混乱的学术文档转换为符合格式规范的Word文档。

## 📌 项目状态

✅ **阶段1 POC完成** - 保真格式版本

### 核心特性
- ✅ **100%内容保真**：完整保留原文档内容，不做任何修改
- ✅ **表格支持**：完整提取和渲染Word表格
- ✅ **无空行问题**：优化的内容拼接逻辑
- ✅ **AI智能生成**：仅用于生成摘要和关键词
- ✅ **格式规范**：符合中文作业格式规范

## 🚀 快速开始

### 环境要求
- Python 3.8+
- Windows / macOS / Linux

### 安装依赖

```bash
cd backend
python -m pip install -r requirements.txt
```

### 配置API密钥

创建 `backend/.env` 文件：

```env
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com
```

### 完整工作流

```bash
cd backend

# 步骤1: 提取完整文档（包含表格）
python extract_document_full.py

# 步骤2: 保真转换（AI仅生成元数据）
python convert_preserving.py

# 步骤3: 创建Word模板
python create_template.py

# 步骤4: 生成格式化文档
python test_preserving_format.py

# 输出文件: backend/output/thesis_preserving_format.docx
```

## 📁 项目结构

```
essay_format/
├── backend/
│   ├── app/
│   │   ├── services/
│   │   │   └── template_renderer.py      # 模板渲染引擎
│   │   └── utils/
│   │       └── reference_formatter.py    # 参考文献格式化（GB/T 7714）
│   ├── tests/
│   │   ├── sample_document_full.json     # 提取的完整文档（含表格）
│   │   ├── converted_preserving.json     # 转换后的结构化数据
│   │   └── test_renderer.py              # 单元测试
│   ├── templates/
│   │   └── template_assignment.docx      # Word模板
│   ├── output/
│   │   └── thesis_preserving_format.docx # 最终输出文档
│   ├── extract_document_full.py          # 步骤1: 文档提取
│   ├── convert_preserving.py             # 步骤2: 数据转换
│   ├── create_template.py                # 步骤3: 模板创建
│   ├── test_preserving_format.py         # 步骤4: 格式化测试
│   ├── requirements.txt                  # Python依赖
│   └── .env                              # API配置（需自行创建）
├── docs/
│   ├── PRD.md                            # 产品需求文档
│   └── assinment_format.md               # 作业格式规范
├── CLAUDE.md                             # AI编码指南
├── README.md                             # 本文件
├── CLEANUP_REPORT.md                     # 项目清理报告
├── cleanup_project.py                    # 项目清理工具
└── 微博小红书性别议题极化研究.docx     # 样本文档
```

## 🔧 核心组件

### 1. 文档提取 (extract_document_full.py)
- 提取段落和表格
- 保留原始顺序
- 支持多种样式

### 2. 保真转换 (convert_preserving.py)
- AI仅生成元数据（摘要、关键词）
- 100%保留原文内容
- 嵌入表格数据

### 3. 模板渲染 (template_renderer.py)
- 基于docxtpl + Jinja2
- 预配置格式样式
- 动态内容注入

### 4. 参考文献格式化 (reference_formatter.py)
- GB/T 7714标准
- 拼音排序
- 多种文献类型支持

## 🎨 格式规范

项目遵循 `docs/assinment_format.md` 中定义的作业格式规范：

| 内容 | 字体 | 字号 | 加粗 | 对齐 |
|------|------|------|------|------|
| 论文题目 | 黑体 | 二号 | 否 | 居中 |
| 一级标题 | 宋体 | 四号 | **是** | - |
| 二级标题 | 宋体 | 四号 | 否 | - |
| 正文 | 宋体 | 小四 | 否 | - |

**关键设置**：
- 页边距：上下2.54cm，左右2.50cm
- 行距：固定值22pt

## 🧪 测试

```bash
# 运行所有测试
cd backend
pytest tests/ -v --cov=app

# 运行特定测试
pytest tests/test_renderer.py -v

# 查看测试覆盖率
pytest tests/ --cov=app --cov-report=html
```

## 📊 技术栈

### 当前实现（阶段1）
- **文档处理**: docxtpl 0.20.2, python-docx 1.2.0
- **模板引擎**: Jinja2 3.1.6
- **中文处理**: pypinyin 0.55.0
- **AI集成**: OpenAI SDK 1.109.1 (DeepSeek API)
- **测试**: pytest 8.4.2, pytest-cov 7.0.0

### 计划实现（阶段2-3）
- **后端框架**: FastAPI + Celery + Redis
- **前端**: Uni-app (Vue 3)
- **云存储**: OSS

## 📖 数据结构

系统使用标准化的JSON结构：

```json
{
  "meta": {
    "title_cn": "论文标题",
    "author": "作者",
    "abstract_zh": "中文摘要（AI生成）",
    "keywords_zh": ["关键词1", "关键词2"],
    "abstract_en": "English abstract (AI generated)",
    "keywords_en": ["keyword1", "keyword2"]
  },
  "content_tree": [
    {
      "title": "第一章 绪论",
      "content": "原文内容（100%保留）",
      "tables": [[["单元格1", "单元格2"]]],
      "subsections": [
        {
          "title": "1.1 研究背景",
          "content": "原文内容"
        }
      ]
    }
  ],
  "references": [
    {
      "type": "M",
      "formatted": "[1] 作者. 书名[M]. 出版社, 年份."
    }
  ]
}
```

## 🗺️ 开发路线图

### ✅ 阶段1 - POC原型（已完成）
- [x] 文档提取（支持表格）
- [x] 内容保真转换
- [x] 模板渲染实现
- [x] 参考文献格式化
- [x] 格式规范遵循
- [x] 完整工作流验证

### 📋 阶段2 - 后端与AI集成（计划中）
- [ ] FastAPI框架搭建
- [ ] Celery任务队列
- [ ] 增强AI集成
- [ ] 支持多种文档格式（PDF、LaTeX）

### 📋 阶段3 - 前端开发（计划中）
- [ ] Uni-app界面（Web + 微信小程序）
- [ ] API集成
- [ ] 云端部署

## 📚 文档

- [产品需求文档 (PRD)](docs/PRD.md) - 完整的产品规划
- [作业格式规范](docs/assinment_format.md) - 主要格式规范
- [AI编码指南 (CLAUDE.md)](CLAUDE.md) - 开发者指南
- [项目清理报告](CLEANUP_REPORT.md) - 结构优化说明

## 🔍 关键改进

### 保真格式版本 vs 旧版本

| 特性 | 旧版本 | 保真版本 |
|------|--------|----------|
| 表格支持 | ❌ 丢失 | ✅ 完整保留 |
| 空行问题 | ❌ 大量空行 | ✅ 无多余空行 |
| 内容保真 | ❌ AI润色修改 | ✅ 100%原文 |
| AI作用 | 处理全部内容 | 仅生成元数据 |

### 测试结果
- ✅ 9个章节完整提取
- ✅ 4个表格成功保留
- ✅ 74个段落（100%原文）
- ✅ 45.95 KB输出文档
- ✅ 格式符合规范

## 🤝 贡献

欢迎提交Issue和Pull Request！

开发前请阅读：
1. [CLAUDE.md](CLAUDE.md) - AI编码指南
2. [docs/PRD.md](docs/PRD.md) - 产品需求文档

## 📄 许可

MIT License

## 🙏 致谢

- docxtpl - Word模板引擎
- python-docx - Word文档处理
- DeepSeek - AI能力支持

---

**项目地址**: https://github.com/qbu11/CN_essay_format

**当前版本**: Phase 1 POC - Preserving Format Version

**最后更新**: 2025-12-25
