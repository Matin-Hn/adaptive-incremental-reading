# AIR — Adaptive Incremental Reading

**Read technical books from the big picture to the details, at your own depth.**

AIR is an [Agent Skill](https://agentskills.io/) that turns a book into a personalized reading edition. It builds knowledge incrementally, adapts to what you already know, and defaults to fluent Persian with English technical terminology preserved.

The result is a self-contained HTML file you can read offline, at your own pace.

[Quick start](#quick-start) · [Example](#see-air-in-action) · [What you get](#what-you-get) · [How it works](#how-air-works) · [Limitations](#current-status)

## Quick start

Install AIR with the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add Matin-Hn/adaptive-incremental-reading -g
```

Select your agent when prompted. Omit `-g` for a project-specific installation.

<details>
<summary>Manual installation for Codex</summary>

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/Matin-Hn/adaptive-incremental-reading.git ~/.agents/skills/adaptive-incremental-reading
```

Open a new conversation after installing. Other Agent Skills-compatible clients can use their own skills directory. Keep the entire skill folder together.

</details>

Give your agent a PDF, EPUB, or other supported text and a prompt like this:

```text
Use $adaptive-incremental-reading to prepare this book for independent study.
I know the basics of backend development.
Focus on architectural decisions, mechanisms, and trade-offs.
Write in Persian and keep English technical terms.
```

If you do not specify your background or goals, AIR uses relevant context and asks focused questions when necessary.

## Why AIR?

A technical book can contain hundreds of pages of valuable ideas mixed with familiar material and repeated explanations. A single summary often loses the reasoning and examples that make those ideas useful.

AIR combines three approaches:

- **Hierarchical summarization** — build a map of the book before studying individual concepts.
- **Incremental learning** — each deeper level adds knowledge, with optional reminders of earlier material.
- **Adaptive reading** — vary the number of levels and the depth of each topic based on the source and the reader.

The goal is to make independent study easier without sacrificing the author's important arguments, examples, and caveats.

## See AIR in action

Suppose you are studying Coupling in a software architecture book. Instead of repeating the same definition at increasing lengths, a reading path might progress like this:

| Level | What you learn |
| --- | --- |
| 1 · Mental model | A change to one component can require changes to others. |
| 2 · Mechanism | Components can depend on each other's availability, even when their data contracts are stable. |
| 3 · Trade-offs | Asynchronous messaging can reduce Temporal Coupling, while introducing Eventual Consistency and complex failure handling. |
| 4 · Application | Examine which dependencies in your codebase require synchronous responses and evaluate alternatives. |

Here is an illustrative passage in AIR's default Persian writing style:

> برای کاهش `Temporal Coupling`، می‌توان بعضی ارتباطات میان سرویس‌ها را ناهم‌زمان کرد. در این حالت، اختلال یک سرویس لزوماً سرویس دیگر را متوقف نمی‌کند. با این حال، باید هزینه‌هایی مانند `Eventual Consistency` و مدیریت پیام‌های تکراری را در نظر گرفت.

The four levels above are illustrative. A dense topic may need more depth; a familiar one may need only a brief reminder. Each level should be useful even if you stop reading there.

## What you get

- **Personalized content:** compact treatment of familiar concepts and more detail for new ones.
- **Natural Persian prose:** English technical terms such as Coupling, Cohesion, and Dependency Injection remain intact.
- **Meaningful visuals:** useful source figures, redrawn technical diagrams, or clearly identified AI illustrations, where appropriate.
- **Focused reading:** source locations, optional explanations, and prerequisite reminders stay outside the main reading flow.
- **Offline reader:** responsive RTL layout with bidirectional text, LTR code blocks, embedded images, light/dark styling, and chapter navigation.
- **Reading progress:** mark sections as read, already familiar, or worth revisiting; resume where you left off when browser storage is available.

## How AIR works

1. Inspect the source and the reader's existing knowledge.
2. Map the book's concepts, dependencies, arguments, and relevant visuals.
3. Choose the depth of each topic, then organize it into incremental levels.
4. Write and verify the edition, keeping AI additions distinct from the author's ideas.
5. Render the edition in the requested format.

The agent handles reading, interpretation, translation, and editorial judgment. The bundled Python utilities extract text and render the offline HTML; they do not call a model themselves.

## Requirements

- An Agent Skills-compatible client with access to the source.
- Python 3.9+ for the bundled utilities.
- Poppler (`pdftotext`) for PDF extraction. On Debian/Ubuntu, install `poppler-utils`.
- A modern browser for the HTML reader.

The Skills CLI installer additionally requires Node.js (see its [requirements](https://github.com/vercel-labs/skills#quick-start)).

## FAQ

**Do I need to know Persian?**  
Persian with English technical terms is the default. You can request another language; the agent is responsible for adapting the content and reader presentation.

**What file formats are supported?**  
The bundled extractor supports PDF, EPUB, UTF-8 TXT, and Markdown. HTML is the implemented output renderer. The skill includes guidance for agent-driven DOCX, PDF, and EPUB exports, although those workflows have not been independently tested.

**Does it handle scanned books and illustrations?**  
Scanned pages require OCR or another document reader. Complex figures, tables, and code require inspection against the original. AIR instructs the agent to report substantive extraction gaps.

**Can I read without an AI agent?**  
Yes, once the HTML edition has been generated. Progress depends on local browser storage and is specific to the browser and file location. The content remains readable when storage is unavailable.

**Is the entire process offline?**  
The bundled extraction and rendering utilities work on local files. AI processing depends on the host and model you use; the generated HTML reader does not require a server or network connection. Only provide source material you are authorized to process.

## Repository

- [SKILL.md](SKILL.md) — workflow, adaptive depth, and quality checks.
- [references/editorial.md](references/editorial.md) — terminology and writing rules.
- [references/edition.md](references/edition.md) — edition schema and export guidance.
- [scripts/extract.py](scripts/extract.py) — source text and location manifest.
- [scripts/render.py](scripts/render.py) and [assets/reader.html](assets/reader.html) — offline HTML renderer and reading interface.
- [agents/openai.yaml](agents/openai.yaml) — agent-facing installation metadata.

<details>
<summary>Run the utilities directly</summary>

```bash
python3 scripts/extract.py book.pdf extracted-book
# Have an agent prepare edition.json using references/edition.md.
python3 scripts/render.py edition.json book-air.html
```

Keep source books, reader profiles, and generated editions in a separate working directory.

</details>

## Current status

AIR is an early implementation. PDF/EPUB extraction, RTL/BiDi layout, mobile and desktop reading, offline navigation, and local progress have been exercised with small samples. Full-length book processing and alternative export formats still need end-to-end validation. The Skills CLI install path follows its documented repository format and has not been tested end-to-end for AIR.

For bugs or suggestions, [open an issue](https://github.com/Matin-Hn/adaptive-incremental-reading/issues). Useful reports include the source format, reading goal, and an authorized, minimal example of the expected and actual behavior. Please avoid uploading private or copyrighted book content.

