# LinkedIn Carousel Pipeline

A Python pipeline for generating dark-themed, enterprise-grade LinkedIn carousel PDFs from YAML slide configs.

Built for the [linkedin.com/in/syedumarahmed](https://linkedin.com/in/syedumarahmed) content series covering AI strategy, BFSI automation, and agentic AI implementation.

---

## What it produces

Multi-slide PDFs (1080x1080pt square) ready for LinkedIn document posts. Each slide type is purpose-built for enterprise AI content:

| Slide type | Purpose |
|---|---|
| `cover` | Opening slide with title, subtitle, author badge |
| `content` | Eyebrow + title + bullet points |
| `stat` | Single big metric with context |
| `twostat` | Two metrics side by side |
| `quote` | Pull quote with attribution |
| `cta` | Closing slide with comment prompt |

---

## Setup

```bash
git clone https://github.com/[your-handle]/linkedin-carousel-pipeline
cd linkedin-carousel-pipeline
pip install -r requirements.txt
```

---

## Usage

### Generate a carousel from a YAML config

```bash
python generate.py slides/agentic_ai_bfsi.yaml
# Output: outputs/agentic_ai_bfsi.pdf
```

### Specify a custom output path

```bash
python generate.py slides/agentic_ai_bfsi.yaml --out outputs/my_post.pdf
```

### List available themes

```bash
python generate.py --list-themes
```

---

## Themes

Each theme applies a topic-specific accent color ramp over the shared dark background (`#0D1117`).

| Key | Topic | Accent |
|---|---|---|
| `bfsi` | Banking & Financial Services | Blue |
| `government` | Government & Public Sector | Purple |
| `automation` | RPA & Process Automation | Green |
| `agentic` | Agentic AI & LLM Workflows | Amber |
| `strategy` | AI Strategy & Advisory | Coral |
| `data` | Data & Analytics | Teal |
| `risk` | Risk & Compliance | Red |
| `rag` | RAG & LLM Architecture | Blue |

---

## YAML config structure

```yaml
theme: agentic              # theme key from the table above
title: "My Carousel"        # PDF metadata title
hashtags: "#AI #BFSI"       # default footer hashtags for all slides

slides:

  - type: cover
    tag: "Agentic AI"
    title: "Your main headline here"
    subtitle: "A one-line supporting statement."

  - type: content
    eyebrow: "The problem"
    title: "Why this matters now"
    points:
      - "First key insight or claim."
      - "Second supporting point."
      - "Third point with specific evidence."

  - type: stat
    eyebrow: "The impact"
    title: "What the numbers show"
    stat: "60%"
    stat_label: "reduction in manual processing time"
    context: "Supporting sentence providing context for the metric."

  - type: twostat
    title: "Two metrics side by side"
    stats:
      - value: "95%"
        label: "Straight-through rate"
      - value: "5%"
        label: "Escalated for review"
    context: "Optional explanation of what the two numbers mean together."

  - type: quote
    quote: "The actual quote text goes here in full."
    attribution: "Name, Title at Organisation"
    context: "Optional framing sentence."

  - type: cta
    tag: "Follow for more"
    title: "Your closing headline"
    cta_line: "Follow for weekly deep-dives on enterprise AI."
    prompt: "Drop your question in the comments."
```

---

## Repo structure

```
linkedin-carousel-pipeline/
├── generate.py             # CLI entry point
├── requirements.txt
├── carousel/
│   ├── __init__.py
│   ├── generator.py        # PDF rendering engine (all slide types)
│   ├── themes.py           # Color themes and accent ramps
│   └── layouts.py          # Drawing primitives and layout constants
├── slides/
│   └── agentic_ai_bfsi.yaml   # Example: Agentic AI for BFSI (8 slides)
└── outputs/                # Generated PDFs (gitignored)
```

---

## Adding a new carousel

1. Create a new YAML file in `slides/`
2. Pick a theme that matches the topic
3. Write slides using the types above
4. Run `python generate.py slides/your_file.yaml`

---

## Style conventions

- No em dashes — use hyphens or restructure the sentence
- No subscript/superscript Unicode characters (ReportLab renders these as black boxes)
- Keep bullet points to one clear idea each
- Stat slides work best with a single large number and a short label

---

## Author

**Syed Umar Ahmed** — Senior AI Advisor | APAC  
[linkedin.com/in/syedumarahmed](https://linkedin.com/in/syedumarahmed)
