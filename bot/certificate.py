from datetime import datetime
from io import BytesIO
import os

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from bot.i18n import format_duration, get_cert_texts, get_level_text

_FONTS_REGISTERED = False
_FONT_REGULAR = "Helvetica"
_FONT_BOLD = "Helvetica-Bold"


def _ensure_fonts() -> tuple[str, str]:
    global _FONTS_REGISTERED, _FONT_REGULAR, _FONT_BOLD
    if _FONTS_REGISTERED:
        return _FONT_REGULAR, _FONT_BOLD

    candidates = [
        (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf", "ArialCustom"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuCustom"),
    ]
    for reg_path, bold_path, family in candidates:
        if os.path.exists(reg_path) and os.path.exists(bold_path):
            pdfmetrics.registerFont(TTFont(family, reg_path))
            pdfmetrics.registerFont(TTFont(f"{family}-Bold", bold_path))
            _FONT_REGULAR = family
            _FONT_BOLD = f"{family}-Bold"
            break

    _FONTS_REGISTERED = True
    return _FONT_REGULAR, _FONT_BOLD


def generate_certificate_pdf(
    full_name: str,
    iq_score: int,
    level_key: str,
    correct_count: int,
    total_count: int,
    duration_seconds: int,
    result_id: int,
    lang: str = "uz",
) -> bytes:
    """Generate a landscape A4 PDF certificate and return its raw bytes."""
    font_reg, font_bold = _ensure_fonts()
    cert_t = get_cert_texts(lang)
    level_label = get_level_text(lang, level_key)
    accuracy_pct = round((correct_count / total_count) * 100) if total_count else 0
    date_str = datetime.now().strftime("%Y-%m-%d")
    cert_code = f"IQ-{date_str.replace('-', '')}-{result_id:05d}"

    buf = BytesIO()
    width, height = landscape(A4)
    c = canvas.Canvas(buf, pagesize=landscape(A4))

    # Background
    c.setFillColor(colors.HexColor("#F8FAFC"))
    c.rect(0, 0, width, height, fill=1, stroke=0)

    # Outer navy border
    margin = 28
    c.setStrokeColor(colors.HexColor("#1E3A8A"))
    c.setLineWidth(4)
    c.rect(margin, margin, width - 2 * margin, height - 2 * margin, fill=0, stroke=1)

    # Inner gold accent border
    inner = 38
    c.setStrokeColor(colors.HexColor("#D97706"))
    c.setLineWidth(1.5)
    c.rect(inner, inner, width - 2 * inner, height - 2 * inner, fill=0, stroke=1)

    # Top header banner
    c.setFillColor(colors.HexColor("#1E3A8A"))
    c.setFont(font_bold, 26)
    c.drawCentredString(width / 2, height - 95, cert_t["title"])

    # Divider line
    c.setStrokeColor(colors.HexColor("#D97706"))
    c.setLineWidth(2)
    c.line(width / 2 - 180, height - 112, width / 2 + 180, height - 112)

    # Subtitle
    c.setFillColor(colors.HexColor("#475569"))
    c.setFont(font_reg, 14)
    c.drawCentredString(width / 2, height - 150, cert_t["subtitle"])

    # Recipient name
    c.setFillColor(colors.HexColor("#0F172A"))
    c.setFont(font_bold, 32)
    c.drawCentredString(width / 2, height - 198, full_name[:42])

    # IQ Score badge box
    box_w, box_h = 220, 105
    box_x = (width - box_w) / 2
    box_y = height - 335
    c.setFillColor(colors.HexColor("#1E3A8A"))
    c.roundRect(box_x, box_y, box_w, box_h, 12, fill=1, stroke=0)

    c.setFillColor(colors.HexColor("#FBBF24"))
    c.setFont(font_bold, 12)
    c.drawCentredString(width / 2, box_y + box_h - 24, cert_t["score_label"])

    c.setFillColor(colors.white)
    c.setFont(font_bold, 44)
    c.drawCentredString(width / 2, box_y + 24, str(iq_score))

    # Classification level
    c.setFillColor(colors.HexColor("#1E293B"))
    c.setFont(font_bold, 16)
    c.drawCentredString(width / 2, box_y - 32, f"{cert_t['level_label']}: {level_label}")

    # Stats row
    stats_y = box_y - 72
    c.setFillColor(colors.HexColor("#334155"))
    c.setFont(font_reg, 12)
    stats_text = (
        f"{cert_t['accuracy_label']}: {correct_count}/{total_count} ({accuracy_pct}%)    |    "
        f"{cert_t['time_label']}: {format_duration(duration_seconds)}    |    "
        f"{cert_t['date_label']}: {date_str}"
    )
    c.drawCentredString(width / 2, stats_y, stats_text)

    # Footer & Certificate ID
    c.setFillColor(colors.HexColor("#64748B"))
    c.setFont(font_reg, 10)
    c.drawString(inner + 16, inner + 16, f"{cert_t['id_label']}: {cert_code}")
    c.drawRightString(width - inner - 16, inner + 16, cert_t["footer"])

    c.showPage()
    c.save()
    return buf.getvalue()
