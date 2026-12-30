# AIR — Adaptive Incremental Reading

An agent skill for turning long technical books into personalized, layered reading editions, with natural Persian prose, English technical terminology, and a self-contained offline reader.

AIR is designed for software engineers and other technical readers who prefer top-down learning and want to spend more of their reading time on ideas they have yet to understand.

## Why AIR?

Technical books often introduce familiar concepts, repeat explanations, or take many pages to get to the most useful detail. Conventional summaries can also lose the author's reasoning, examples, and important trade-offs.

AIR combines hierarchical summarization, progressive disclosure, and reader-aware compression. It aims to improve understanding per unit of cognitive effort.

| Principle | How AIR applies it |
| --- | --- |
| Top-down learning | Start with the book's central problem, mental model, and connections between concepts. |
| Incremental levels | Each deeper level adds meaningful knowledge. Short prerequisite reminders remain available without repeating entire explanations. |
| Adaptive depth | Determine the number of levels and the depth of each topic from the book, the reader's goal, and evidence of prior knowledge. |
| Terminology preservation | Keep terms such as Coupling, Cohesion, and Dependency Injection in English within natural Persian sentences. |
| Source fidelity | Preserve significant examples, reasoning, caveats, and trade-offs. Keep source locations in an optional appendix. |
| Independent reading | Produce an offline HTML edition with RTL/BiDi rendering, illustrations, and reading progress. |

## Installation

Clone this repository into your personal agent skills directory. For Codex, a typical local installation is:

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/Matin-Hn/adaptive-incremental-reading.git ~/.agents/skills/adaptive-incremental-reading
```

Open a new conversation and invoke the skill. For other Agent Skills-compatible clients, place the repository in the client's documented skills directory. Keep the references, scripts, and assets beside `SKILL.md`.

## Usage

Provide a book or excerpt that the agent can access, then ask:

```text
Use $adaptive-incremental-reading to prepare this book for independent study.
I understand basic backend development. Focus on the architecture decisions
and trade-offs that are new to me. Use Persian with English technical terms.
```

Or in Persian:

<div dir="rtl">

> با اسکیل AIR این کتاب را به یک نسخهٔ مطالعاتی مستقل تبدیل کن. ابتدا تصویر کلی را ارائه بده و در هر سطح دانش جدیدی اضافه کن. متن فارسی روان باشد و اصطلاحات تخصصی انگلیسی حفظ شوند.

</div>

You can specify your existing knowledge, desired scope, preferred language, output format, and learning goals. If those details are missing, the agent should infer only what the available context supports and ask focused questions when the answers would materially change the edition.

## Example: Coupling

An illustrative reading path might look like this:

| Level | New knowledge |
| --- | --- |
| 1 — Mental model | Understand how a change to one component may affect other components. |
| 2 — Mechanisms | Explore dependencies on data structures, behavior, and synchronous availability. |
| 3 — Trade-offs | Understand how asynchronous communication can reduce temporal dependencies while introducing eventual consistency and message-handling complexity. |
| 4 — Application | Recognize problematic dependencies in a real codebase and evaluate alternative designs. |

This is an example, not a prescribed four-level structure. AIR can use fewer or more levels, and a reader can go deeper into one topic without studying every other topic at the same depth.

<div dir="rtl">

نمونهٔ متن فارسی:

برای کاهش `Temporal Coupling` می‌توان بعضی ارتباطات بین سرویس‌ها را به‌صورت `Asynchronous` انجام داد. با این انتخاب، اختلال یک سرویس لزوماً اجرای سرویس دیگر را متوقف نمی‌کند، اما مدیریت `Eventual Consistency` و پیام‌های تکراری اهمیت بیشتری پیدا می‌کند.

</div>

## Reading experience

The default deliverable is a single HTML file that can be opened locally in a modern browser without a server or internet connection.

- Right-to-left Persian paragraphs with isolated left-to-right English terms and code.
- Linear reading across levels, with links to deeper material on a specific topic.
- Optional prerequisite reminders, AI explanations, and source references.
- Embedded local images and diagrams, with their origin identified.
- Reading status: read, already familiar, or revisit later.
- Resume and progress saved in browser storage when available.
- Responsive layout, system light/dark theme, and print styling.

Progress is local to the browser and file location. If storage is unavailable, the edition remains readable and progress lasts only for the open session.

## How it works

```text
Source book + reader context
          |
          v
Extract and inspect source material
          |
          v
Map concepts, dependencies, and coverage
          |
          v
Plan adaptive, incremental levels
          |
          v
Draft in the requested language and verify fidelity
          |
          v
Render a self-contained reading edition
```

The agent performs analysis, editorial decisions, translation, and quality checks. Python utilities handle extraction and HTML rendering; they do not call an AI model themselves.

## Repository layout

```text
.
├── SKILL.md                 # Main workflow and quality rules
├── agents/openai.yaml       # Agent interface metadata
├── references/
│   ├── editorial.md         # Persian prose and terminology policy
│   └── edition.md           # Content schema and export instructions
├── scripts/
│   ├── extract.py           # Source extraction and location manifest
│   └── render.py            # Offline HTML renderer
└── assets/
    └── reader.html          # RTL reading interface
```

## Requirements and utilities

- An agent that supports Agent Skills and can access local source files.
- Python 3.9 or later for the bundled utilities.
- Poppler's `pdftotext` for PDF text extraction (on Debian/Ubuntu, install `poppler-utils`).
- A modern browser for HTML reading.

Extract a supported local document into a new directory:

```bash
python3 scripts/extract.py book.pdf extracted-book
```

The extractor supports PDF, EPUB, UTF-8 TXT, and Markdown. Scanned pages, complex tables, code, and figures may need additional inspection or OCR.

After the agent prepares an edition JSON according to [the schema](references/edition.md), render it with:

```bash
python3 scripts/render.py edition.json book-air.html
```

Use a separate working directory for book content and generated editions. The skill folder should contain only reusable resources.

## Current status and limitations

AIR is an initial implementation. Basic PDF/EPUB extraction, Persian/English rendering, mobile/desktop layouts, offline navigation, and progress persistence have been tested with small illustrative samples. End-to-end processing of a full-length book has not yet been validated.

HTML is the implemented default renderer. DOCX, PDF, and EPUB output can be requested, and the skill includes guidance for agent-driven exports, but those alternative export workflows have not been independently tested. Output quality depends on the source, extraction quality, the agent's reasoning, and the available reader context.

Use only source material you are authorized to process. This repository does not include any published books or private reader profiles.
