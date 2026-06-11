"""
Layout constants and low-level drawing helpers.
All coordinates are in ReportLab points (72 per inch).
Canvas origin is bottom-left; we convert to top-down via y_from_top().
"""

from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color
from carousel.themes import (
    BG, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_MUTED,
    CARD_BG, CARD_BORDER, DIVIDER,
    LINKEDIN_HANDLE, AUTHOR_NAME, AUTHOR_TITLE,
)

# Slide dimensions: 1080x1080pt square (1:1 for LinkedIn)
W = 1080
H = 1080

# Margins
MARGIN_X = 72      # 1 inch sides
MARGIN_TOP = 72
MARGIN_BOTTOM = 90
CONTENT_W = W - (MARGIN_X * 2)

# Footer
FOOTER_H = 64
FOOTER_Y = 0

# Typography scale
FONT_COVER_TITLE = 64
FONT_COVER_SUB = 28
FONT_SLIDE_EYEBROW = 20
FONT_SLIDE_TITLE = 48
FONT_SLIDE_SUBTITLE = 26
FONT_BODY = 24
FONT_BODY_SM = 20
FONT_CAPTION = 17
FONT_FOOTER = 16
FONT_STAT_BIG = 96
FONT_STAT_LABEL = 26
FONT_TAG = 18

# Line heights
LH_BODY = 34
LH_TITLE = 56

def y(val: float) -> float:
    """Convert top-down Y coordinate to ReportLab bottom-up Y."""
    return H - val

def draw_background(c: canvas.Canvas):
    """Fill slide with dark background."""
    c.setFillColor(BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)

def draw_footer(c: canvas.Canvas, theme: dict, slide_num: int, total: int, hashtags: str = ""):
    """Draw bottom footer bar with LinkedIn handle and slide counter."""
    # Footer background
    c.setFillColor(CARD_BG)
    c.rect(0, 0, W, FOOTER_H, fill=1, stroke=0)

    # Top border line
    c.setStrokeColor(theme["primary"])
    c.setLineWidth(2)
    c.line(0, FOOTER_H, W, FOOTER_H)

    # LinkedIn handle (left)
    c.setFont("Helvetica", FONT_FOOTER)
    c.setFillColor(theme["highlight"])
    c.drawString(MARGIN_X, 22, LINKEDIN_HANDLE)

    # Hashtags (center) if provided
    if hashtags:
        c.setFont("Helvetica", FONT_FOOTER - 2)
        c.setFillColor(TEXT_MUTED)
        c.drawCentredString(W / 2, 22, hashtags)

    # Slide counter (right)
    counter_text = f"{slide_num} / {total}"
    c.setFont("Helvetica-Bold", FONT_FOOTER)
    c.setFillColor(TEXT_SECONDARY)
    c.drawRightString(W - MARGIN_X, 22, counter_text)

def draw_top_accent(c: canvas.Canvas, theme: dict):
    """Draw a thin colored line at the very top of the slide."""
    c.setStrokeColor(theme["primary"])
    c.setLineWidth(4)
    c.line(0, H, W, H)

def draw_tag(c: canvas.Canvas, theme: dict, text: str, x: float, top_y: float, height: float = 32):
    """Draw a pill-shaped topic tag."""
    text_w = len(text) * (FONT_TAG * 0.62)
    pad_x = 20
    tag_w = text_w + pad_x * 2
    tag_y = y(top_y + height)

    c.setFillColor(theme["tag_bg"])
    c.roundRect(x, tag_y, tag_w, height, 6, fill=1, stroke=0)

    c.setFillColor(theme["tag_text"])
    c.setFont("Helvetica-Bold", FONT_TAG)
    c.drawString(x + pad_x, tag_y + 9, text)

    return tag_w

def draw_card(c: canvas.Canvas, x: float, top_y: float, w: float, h: float, radius: int = 12):
    """Draw a rounded card background."""
    c.setFillColor(CARD_BG)
    c.setStrokeColor(CARD_BORDER)
    c.setLineWidth(1)
    c.roundRect(x, y(top_y + h), w, h, radius, fill=1, stroke=1)

def draw_divider(c: canvas.Canvas, top_y: float, color: Color = None, width: float = CONTENT_W):
    """Draw a horizontal divider line."""
    c.setStrokeColor(color or DIVIDER)
    c.setLineWidth(1)
    c.line(MARGIN_X, y(top_y), MARGIN_X + width, y(top_y))

def draw_wrapped_text(
    c: canvas.Canvas,
    text: str,
    x: float,
    top_y: float,
    max_width: float,
    font: str,
    font_size: float,
    color: Color,
    line_height: float,
    max_lines: int = 20,
) -> float:
    """
    Draw text with word-wrapping. Returns the bottom Y (top-down) after drawing.
    Replaces em dashes with hyphens per style guide.
    """
    text = text.replace("\u2014", " - ").replace("--", " - ")
    words = text.split()
    lines = []
    current = []

    c.setFont(font, font_size)

    for word in words:
        test = " ".join(current + [word])
        if c.stringWidth(test, font, font_size) <= max_width:
            current.append(word)
        else:
            if current:
                lines.append(" ".join(current))
            current = [word]
    if current:
        lines.append(" ".join(current))

    lines = lines[:max_lines]
    c.setFillColor(color)

    for i, line in enumerate(lines):
        draw_y = y(top_y + i * line_height)
        c.drawString(x, draw_y, line)

    return top_y + len(lines) * line_height

def draw_bullet_point(
    c: canvas.Canvas,
    theme: dict,
    text: str,
    x: float,
    top_y: float,
    max_width: float,
    font_size: float = None,
    line_height: float = None,
) -> float:
    """Draw a single bullet point with accent dot. Returns bottom Y."""
    fs = font_size or FONT_BODY
    lh = line_height or LH_BODY
    dot_size = 7
    dot_x = x
    dot_y_raw = top_y + fs * 0.72
    text_x = x + 28

    c.setFillColor(theme["primary"])
    c.circle(dot_x + dot_size / 2, y(dot_y_raw), dot_size / 2, fill=1, stroke=0)

    bottom = draw_wrapped_text(
        c, text, text_x, top_y,
        max_width - 28, "Helvetica", fs,
        TEXT_PRIMARY, lh
    )
    return bottom + 10
