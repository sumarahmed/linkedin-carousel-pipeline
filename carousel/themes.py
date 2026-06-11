"""
Theme system for LinkedIn carousel pipeline.
Each theme defines an accent color ramp for a topic category.
BG, text, and structural colors are fixed across all themes.
"""

from reportlab.lib.colors import HexColor

# Fixed structural colors
BG = HexColor("#0D1117")
TEXT_PRIMARY = HexColor("#F0F6FC")
TEXT_SECONDARY = HexColor("#8B949E")
TEXT_MUTED = HexColor("#484F58")
CARD_BG = HexColor("#161B22")
CARD_BORDER = HexColor("#21262D")
DIVIDER = HexColor("#21262D")

# LinkedIn handle
LINKEDIN_HANDLE = "linkedin.com/in/syedumarahmed"
AUTHOR_NAME = "Syed Umar Ahmed"
AUTHOR_TITLE = "Senior AI Advisor | APAC"

# Topic accent themes — (primary, secondary, highlight)
THEMES = {
    "bfsi": {
        "name": "BFSI",
        "primary": HexColor("#1F6FEB"),     # Blue
        "secondary": HexColor("#388BFD"),
        "highlight": HexColor("#58A6FF"),
        "tag_bg": HexColor("#0D2547"),
        "tag_text": HexColor("#58A6FF"),
    },
    "government": {
        "name": "Government",
        "primary": HexColor("#8957E5"),     # Purple
        "secondary": HexColor("#A371F7"),
        "highlight": HexColor("#BC8CFF"),
        "tag_bg": HexColor("#1A0F2E"),
        "tag_text": HexColor("#BC8CFF"),
    },
    "automation": {
        "name": "Automation",
        "primary": HexColor("#2EA043"),     # Green
        "secondary": HexColor("#3FB950"),
        "highlight": HexColor("#56D364"),
        "tag_bg": HexColor("#0A1F0F"),
        "tag_text": HexColor("#56D364"),
    },
    "agentic": {
        "name": "Agentic AI",
        "primary": HexColor("#E3B341"),     # Amber
        "secondary": HexColor("#F0C040"),
        "highlight": HexColor("#FFC837"),
        "tag_bg": HexColor("#271F00"),
        "tag_text": HexColor("#FFC837"),
    },
    "strategy": {
        "name": "AI Strategy",
        "primary": HexColor("#F78166"),     # Coral
        "secondary": HexColor("#FF9A7B"),
        "highlight": HexColor("#FFBC91"),
        "tag_bg": HexColor("#2D1309"),
        "tag_text": HexColor("#FFBC91"),
    },
    "data": {
        "name": "Data & Analytics",
        "primary": HexColor("#39C5CF"),     # Teal
        "secondary": HexColor("#56D4DE"),
        "highlight": HexColor("#76E3ED"),
        "tag_bg": HexColor("#051F22"),
        "tag_text": HexColor("#76E3ED"),
    },
    "risk": {
        "name": "Risk & Compliance",
        "primary": HexColor("#DA3633"),     # Red
        "secondary": HexColor("#F85149"),
        "highlight": HexColor("#FF7B72"),
        "tag_bg": HexColor("#2D1010"),
        "tag_text": HexColor("#FF7B72"),
    },
    "rag": {
        "name": "RAG & LLMs",
        "primary": HexColor("#1F6FEB"),
        "secondary": HexColor("#388BFD"),
        "highlight": HexColor("#58A6FF"),
        "tag_bg": HexColor("#0D2547"),
        "tag_text": HexColor("#58A6FF"),
    },
}

def get_theme(name: str) -> dict:
    """Return theme dict, falling back to bfsi if not found."""
    return THEMES.get(name.lower(), THEMES["bfsi"])
