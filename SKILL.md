
---
name: auto-study-notes
description: Automatically extract, summarize, and archive knowledge points from learning conversations into categorized local files. Use when the user is learning with AI and wants to capture key concepts, definitions, explanations, or insights for later review. Triggers when discussing educational topics, technical concepts, or when the user explicitly asks to save/archive knowledge points.
---

# Auto Study Notes

Automatically capture and organize knowledge points from your learning conversations into structured, categorized notes.

## Core Workflow

When engaged in a learning conversation:

1. **Identify knowledge points** - Recognize key concepts, definitions, explanations, examples, or insights being discussed
2. **Extract and summarize** - Distill the knowledge into concise, reviewable notes
3. **Categorize** - Organize by subject/topic (e.g., programming, math, language, etc.)
4. **Archive locally** - Write to organized markdown files in `~/study-notes/`

## When to Activate

Activate this skill when:
- User is learning a new concept or technology
- Discussion involves explanations, definitions, or how-to knowledge
- User explicitly says "save this" or "记住这个知识点"
- Conversation contains educational Q&A patterns

## Note Organization

Notes are organized in: `~/study-notes/<category>/<date>-<topic>.md`

Example structure:
```
~/study-notes/
├── programming/
│   ├── 2026-03-18-python-decorators.md
│   └── 2026-03-18-git-rebase.md
├── math/
│   └── 2026-03-18-linear-algebra.md
└── language/
    └── 2026-03-18-english-idioms.md
```

## Note Format

Each note includes:
- **Date**: When the knowledge was captured
- **Topic**: Main subject
- **Key Points**: Bulleted summary of concepts
- **Examples**: Code snippets or practical examples if applicable
- **Source**: Reference to the conversation context

## Usage Pattern

**Automatic mode**: Skill activates automatically during learning conversations and periodically saves knowledge points.

**Manual trigger**: User can explicitly request:
- "总结一下刚才讨论的知识点"
- "把这个保存到学习笔记"
- "归档这些内容"

## Script: Archive Knowledge

Use `scripts/archive_knowledge.py` to write notes:

```bash
python3 scripts/archive_knowledge.py \
  --category "programming" \
  --topic "Python decorators" \
  --content "Decorator definition and usage..."
```

The script handles:
- Creating category directories
- Generating timestamped filenames
- Formatting markdown content
- Appending to existing notes if topic matches
