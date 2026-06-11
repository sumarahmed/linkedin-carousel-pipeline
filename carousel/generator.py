"""
Core PDF generator for LinkedIn carousel pipeline.
Supports slide types: cover, content, stat, quote, cta, twostat.
Each slide type receives the canvas, theme, slide data dict, and position.
"""

import os
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.colors import HexColor

from carousel.themes import (
    get_theme, BG, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_MUTED,
    CARD_BG, CARD_BORDER, AUTHOR_NAME, AUTHOR_TITLE, LINKEDIN_HANDLE,
)
from carousel.layouts import (
    W, H, MARGIN_X, MARGIN_TOP, MARGIN_BOTTOM, CONTENT_W, FOOTER_H,
    FONT_COVER_TITLE, FONT_COVER_SUB, FONT_SLIDE_EYEBROW, FONT_SLIDE_TITLE,
    FONT_SLIDE_SUBTITLE, FONT_BODY, FONT_BODY_SM, FONT_CAPTION, FONT_FOOTER,
    FONT_STAT_BIG, FONT_STAT_LABEL, FONT_TAG, LH_BODY, LH_TITLE,
    y, draw_background, draw_footer, draw_top_accent, draw_tag,
    draw_card, draw_divider, draw_wrapped_text, draw_bullet_point,
)


def _safe(text) -> str:
    """Normalize text: replace em dashes, strip None."""
    if text is None:
        return ""
    return str(text).replace("\u2014", " - ").replace("--", " - ")


def render_cover(c, theme: dict, data: dict, slide_num: int, total: int):
    """
    Cover slide layout.
    data keys: title, subtitle, tag, hashtags (optional)
    """
    draw_background(c)

    # Top accent bar
    c.setFillColor(theme["primary"])
    c.rect(0, H - 8, W, 8, fill=1, stroke=0)

    # Large decorative circle (background element)
    c.setFillColor(HexColor("#0D2547") if theme["primary"].hexval() != "#0a1f0f" else HexColor("#0A1F0F"))
    c.circle(W - 80, H - 80, 340, fill=1, stroke=0)
    c.setFillColor(theme["primary"])
    c.setFillAlpha(0.08)
    c.circle(W - 80, H - 80, 340, fill=1, stroke=0)
    c.setFillAlpha(1.0)

    # Accent corner circle
    c.setFillColor(theme["primary"])
    c.setFillAlpha(0.15)
    c.circle(W - 80, H - 80, 200, fill=1, stroke=0)
    c.setFillAlpha(1.0)

    # Topic tag
    tag_text = _safe(data.get("tag", "AI & Automation"))
    draw_tag(c, theme, tag_text.upper(), MARGIN_X, MARGIN_TOP + 10)

    # Title
    title_top = MARGIN_TOP + 80
    title_bottom = draw_wrapped_text(
        c, _safe(data["title"]),
        MARGIN_X, title_top,
        CONTENT_W * 0.78,
        "Helvetica-Bold", FONT_COVER_TITLE,
        TEXT_PRIMARY, LH_TITLE + 10,
        max_lines=5,
    )

    # Divider
    draw_divider(c, title_bottom + 30, theme["primary"], width=120)

    # Subtitle
    if data.get("subtitle"):
        draw_wrapped_text(
            c, _safe(data["subtitle"]),
            MARGIN_X, title_bottom + 54,
            CONTENT_W * 0.75,
            "Helvetica", FONT_COVER_SUB,
            TEXT_SECONDARY, LH_BODY,
        )

    # Author badge (bottom left, above footer)
    badge_y = FOOTER_H + 30
    c.setFillColor(CARD_BG)
    c.roundRect(MARGIN_X, badge_y, 380, 52, 8, fill=1, stroke=0)
    c.setFillColor(theme["primary"])
    c.rect(MARGIN_X, badge_y, 4, 52, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(TEXT_PRIMARY)
    c.drawString(MARGIN_X + 18, badge_y + 30, AUTHOR_NAME)

    c.setFont("Helvetica", 15)
    c.setFillColor(TEXT_SECONDARY)
    c.drawString(MARGIN_X + 18, badge_y + 12, AUTHOR_TITLE)

    draw_footer(c, theme, slide_num, total, data.get("hashtags", ""))


def render_content(c, theme: dict, data: dict, slide_num: int, total: int):
    """
    Content slide with eyebrow + title + bullet points.
    data keys: eyebrow (optional), title, points (list of strings), note (optional)
    """
    draw_background(c)
    draw_top_accent(c, theme)

    cursor = MARGIN_TOP

    # Eyebrow label
    if data.get("eyebrow"):
        c.setFont("Helvetica-Bold", FONT_SLIDE_EYEBROW)
        c.setFillColor(theme["highlight"])
        c.drawString(MARGIN_X, y(cursor), _safe(data["eyebrow"]).upper())
        cursor += 36

    # Title
    title_bottom = draw_wrapped_text(
        c, _safe(data["title"]),
        MARGIN_X, cursor,
        CONTENT_W,
        "Helvetica-Bold", FONT_SLIDE_TITLE,
        TEXT_PRIMARY, LH_TITLE,
        max_lines=3,
    )
    cursor = title_bottom + 8

    # Divider
    draw_divider(c, cursor, theme["primary"], width=80)
    cursor += 30

    # Bullet points
    points = data.get("points", [])
    for point in points:
        cursor = draw_bullet_point(
            c, theme, _safe(point),
            MARGIN_X, cursor,
            CONTENT_W,
        )
        cursor += 8

    # Optional bottom note
    if data.get("note"):
        note_y = H - FOOTER_H - MARGIN_BOTTOM - 10
        c.setFont("Helvetica-Oblique", FONT_BODY_SM)
        c.setFillColor(TEXT_MUTED)
        c.drawString(MARGIN_X, y(note_y), _safe(data["note"]))

    draw_footer(c, theme, slide_num, total, data.get("hashtags", ""))


def render_stat(c, theme: dict, data: dict, slide_num: int, total: int):
    """
    Single big stat slide.
    data keys: eyebrow (optional), stat, stat_label, context (optional), title
    """
    draw_background(c)
    draw_top_accent(c, theme)

    cursor = MARGIN_TOP

    # Eyebrow
    if data.get("eyebrow"):
        c.setFont("Helvetica-Bold", FONT_SLIDE_EYEBROW)
        c.setFillColor(theme["highlight"])
        c.drawString(MARGIN_X, y(cursor), _safe(data["eyebrow"]).upper())
        cursor += 40

    # Title
    title_bottom = draw_wrapped_text(
        c, _safe(data.get("title", "")),
        MARGIN_X, cursor, CONTENT_W,
        "Helvetica-Bold", FONT_SLIDE_TITLE,
        TEXT_PRIMARY, LH_TITLE, max_lines=2,
    )
    cursor = title_bottom + 40

    # Big stat card
    card_h = 280
    draw_card(c, MARGIN_X, cursor, CONTENT_W, card_h)

    stat_center_y = cursor + 80
    c.setFont("Helvetica-Bold", FONT_STAT_BIG)
    c.setFillColor(theme["highlight"])
    c.drawCentredString(W / 2, y(stat_center_y), _safe(data["stat"]))

    c.setFont("Helvetica", FONT_STAT_LABEL)
    c.setFillColor(TEXT_SECONDARY)
    c.drawCentredString(W / 2, y(stat_center_y + 100), _safe(data.get("stat_label", "")))

    cursor += card_h + 40

    # Context text
    if data.get("context"):
        draw_wrapped_text(
            c, _safe(data["context"]),
            MARGIN_X, cursor, CONTENT_W,
            "Helvetica", FONT_BODY,
            TEXT_SECONDARY, LH_BODY,
        )

    draw_footer(c, theme, slide_num, total, data.get("hashtags", ""))


def render_twostat(c, theme: dict, data: dict, slide_num: int, total: int):
    """
    Two stats side by side.
    data keys: title, stats (list of {value, label}), context (optional)
    """
    draw_background(c)
    draw_top_accent(c, theme)

    cursor = MARGIN_TOP

    # Title
    title_bottom = draw_wrapped_text(
        c, _safe(data.get("title", "")),
        MARGIN_X, cursor, CONTENT_W,
        "Helvetica-Bold", FONT_SLIDE_TITLE,
        TEXT_PRIMARY, LH_TITLE, max_lines=2,
    )
    cursor = title_bottom + 40

    stats = data.get("stats", [])[:2]
    card_w = (CONTENT_W - 24) / 2
    card_h = 260

    for i, stat in enumerate(stats):
        card_x = MARGIN_X + i * (card_w + 24)
        draw_card(c, card_x, cursor, card_w, card_h)

        val_y = cursor + 70
        c.setFont("Helvetica-Bold", 72)
        c.setFillColor(theme["highlight"])
        c.drawCentredString(card_x + card_w / 2, y(val_y), _safe(stat.get("value", "")))

        c.setFont("Helvetica", FONT_BODY_SM)
        c.setFillColor(TEXT_SECONDARY)
        lbl = _safe(stat.get("label", ""))
        c.drawCentredString(card_x + card_w / 2, y(val_y + 85), lbl)

    cursor += card_h + 40

    if data.get("context"):
        draw_wrapped_text(
            c, _safe(data["context"]),
            MARGIN_X, cursor, CONTENT_W,
            "Helvetica", FONT_BODY,
            TEXT_SECONDARY, LH_BODY,
        )

    draw_footer(c, theme, slide_num, total, data.get("hashtags", ""))


def render_quote(c, theme: dict, data: dict, slide_num: int, total: int):
    """
    Pull quote slide.
    data keys: quote, attribution (optional), context (optional)
    """
    draw_background(c)
    draw_top_accent(c, theme)

    # Large quote mark
    c.setFont("Helvetica-Bold", 220)
    c.setFillColor(theme["primary"])
    c.setFillAlpha(0.12)
    c.drawString(MARGIN_X - 10, y(320), "\u201c")
    c.setFillAlpha(1.0)

    # Quote text
    quote_top = 160
    quote_bottom = draw_wrapped_text(
        c, _safe(data["quote"]),
        MARGIN_X, quote_top, CONTENT_W,
        "Helvetica-BoldOblique", FONT_SLIDE_SUBTITLE + 4,
        TEXT_PRIMARY, LH_BODY + 8,
        max_lines=8,
    )

    # Accent line
    c.setFillColor(theme["primary"])
    c.rect(MARGIN_X, y(quote_bottom + 30), 60, 4, fill=1, stroke=0)

    # Attribution
    if data.get("attribution"):
        c.setFont("Helvetica-Bold", FONT_BODY_SM)
        c.setFillColor(theme["highlight"])
        c.drawString(MARGIN_X, y(quote_bottom + 60), _safe(data["attribution"]))

    if data.get("context"):
        draw_wrapped_text(
            c, _safe(data["context"]),
            MARGIN_X, quote_bottom + 90, CONTENT_W,
            "Helvetica", FONT_BODY_SM,
            TEXT_SECONDARY, LH_BODY,
        )

    draw_footer(c, theme, slide_num, total, data.get("hashtags", ""))


def render_cta(c, theme: dict, data: dict, slide_num: int, total: int):
    """
    Call to action / closing slide.
    data keys: title, cta_line, prompt (optional), tag (optional)
    """
    draw_background(c)

    # Decorative background circle
    c.setFillColor(theme["primary"])
    c.setFillAlpha(0.06)
    c.circle(W / 2, H / 2, 500, fill=1, stroke=0)
    c.setFillAlpha(1.0)

    c.setFillColor(theme["primary"])
    c.setFillAlpha(0.10)
    c.circle(W / 2, H / 2, 320, fill=1, stroke=0)
    c.setFillAlpha(1.0)

    # Top accent
    c.setFillColor(theme["primary"])
    c.rect(0, H - 8, W, 8, fill=1, stroke=0)

    # Tag
    if data.get("tag"):
        tw = draw_tag(c, theme, _safe(data["tag"]).upper(), MARGIN_X, MARGIN_TOP + 10)

    # Title
    title_top = MARGIN_TOP + 80
    title_bottom = draw_wrapped_text(
        c, _safe(data.get("title", "Follow for more")),
        MARGIN_X, title_top, CONTENT_W,
        "Helvetica-Bold", FONT_COVER_TITLE - 4,
        TEXT_PRIMARY, LH_TITLE,
        max_lines=3,
    )

    # Divider
    draw_divider(c, title_bottom + 30, theme["primary"], width=100)

    # CTA line
    if data.get("cta_line"):
        draw_wrapped_text(
            c, _safe(data["cta_line"]),
            MARGIN_X, title_bottom + 60, CONTENT_W,
            "Helvetica", FONT_SLIDE_SUBTITLE,
            TEXT_SECONDARY, LH_BODY,
            max_lines=3,
        )

    # Comment prompt box
    if data.get("prompt"):
        prompt_y = H - FOOTER_H - 180
        draw_card(c, MARGIN_X, prompt_y, CONTENT_W, 90)
        c.setFont("Helvetica-Bold", FONT_BODY_SM)
        c.setFillColor(theme["highlight"])
        c.drawString(MARGIN_X + 24, y(prompt_y + 28), "Comment below:")
        c.setFont("Helvetica", FONT_BODY_SM)
        c.setFillColor(TEXT_PRIMARY)
        c.drawString(MARGIN_X + 24, y(prompt_y + 56), _safe(data["prompt"]))

    draw_footer(c, theme, slide_num, total, data.get("hashtags", ""))


# Slide type dispatch
RENDERERS = {
    "cover": render_cover,
    "content": render_content,
    "stat": render_stat,
    "twostat": render_twostat,
    "quote": render_quote,
    "cta": render_cta,
}


def generate_carousel(config: dict, output_path: str) -> str:
    """
    Generate a LinkedIn carousel PDF from a config dict.

    config structure:
        theme: str          (theme name from themes.py)
        hashtags: str       (default hashtags for footer)
        slides: list        (list of slide dicts)

    Each slide dict:
        type: str           (cover | content | stat | twostat | quote | cta)
        ... type-specific keys (see renderer docstrings)
    """
    theme_name = config.get("theme", "bfsi")
    theme = get_theme(theme_name)
    slides = config.get("slides", [])
    total = len(slides)
    default_hashtags = config.get("hashtags", "#AI #Automation #BFSI")

    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)

    c = rl_canvas.Canvas(output_path, pagesize=(W, H))
    c.setTitle(config.get("title", "LinkedIn Carousel"))
    c.setAuthor("Syed Umar Ahmed")

    for i, slide in enumerate(slides):
        slide_type = slide.get("type", "content")
        renderer = RENDERERS.get(slide_type, render_content)

        # Inherit hashtags from top-level config if not on slide
        if "hashtags" not in slide:
            slide = {**slide, "hashtags": default_hashtags}

        renderer(c, theme, slide, i + 1, total)
        c.showPage()

    c.save()
    return output_path
