"""
Minimal pure-Python PDF generator.
No external dependencies. Supports multi-page text flow with word wrap,
headings, basic vector shapes (rect, circle, line, arrow, polygon),
and the standard 14 Type-1 fonts (Helvetica family).
"""

import math
import zlib

# ---------- Helvetica AFM widths (1/1000 em) ----------
# Standard Adobe Helvetica widths for printable ASCII.
HELV_W = {
    32: 278, 33: 278, 34: 355, 35: 556, 36: 556, 37: 889, 38: 667, 39: 191,
    40: 333, 41: 333, 42: 389, 43: 584, 44: 278, 45: 333, 46: 278, 47: 278,
    48: 556, 49: 556, 50: 556, 51: 556, 52: 556, 53: 556, 54: 556, 55: 556,
    56: 556, 57: 556, 58: 278, 59: 278, 60: 584, 61: 584, 62: 584, 63: 556,
    64: 1015,
    65: 667, 66: 667, 67: 722, 68: 722, 69: 667, 70: 611, 71: 778, 72: 722,
    73: 278, 74: 500, 75: 667, 76: 556, 77: 833, 78: 722, 79: 778, 80: 667,
    81: 778, 82: 722, 83: 667, 84: 611, 85: 722, 86: 667, 87: 944, 88: 667,
    89: 667, 90: 611,
    91: 278, 92: 278, 93: 278, 94: 469, 95: 556, 96: 333,
    97: 556, 98: 556, 99: 500, 100: 556, 101: 556, 102: 278, 103: 556, 104: 556,
    105: 222, 106: 222, 107: 500, 108: 222, 109: 833, 110: 556, 111: 556, 112: 556,
    113: 556, 114: 333, 115: 500, 116: 278, 117: 556, 118: 500, 119: 722, 120: 500,
    121: 500, 122: 500,
    123: 334, 124: 260, 125: 334, 126: 584,
}


def _w(ch):
    """Width of a single char at 1pt font size."""
    return HELV_W.get(ord(ch), 500) / 1000.0


def text_width(s, size):
    return sum(_w(c) for c in s) * size


def _escape(s):
    """Escape PDF string. Encode to WinAnsiEncoding-ish (Latin-1 best effort)."""
    out = []
    for c in s:
        o = ord(c)
        if c == "\\":
            out.append("\\\\")
        elif c == "(":
            out.append("\\(")
        elif c == ")":
            out.append("\\)")
        elif 32 <= o < 127:
            out.append(c)
        elif o == 8217 or o == 8216:  # curly apostrophes
            out.append("'")
        elif o == 8220 or o == 8221:  # curly quotes
            out.append('"')
        elif o == 8211 or o == 8212:  # en/em dash
            out.append("-")
        elif o == 8226:  # bullet
            out.append("*")
        elif o < 256:
            out.append("\\%03o" % o)
        else:
            out.append("?")
    return "".join(out)


# ---------- Page geometry (A4) ----------
PAGE_W, PAGE_H = 595.0, 842.0
MARGIN_L = 54.0
MARGIN_R = 54.0
MARGIN_T = 60.0
MARGIN_B = 60.0
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R


# ---------- Color palette ----------
INK = (0.13, 0.16, 0.20)        # near-black
INK_SOFT = (0.32, 0.36, 0.42)   # body text
MUTED = (0.55, 0.58, 0.63)
HAIR = (0.86, 0.88, 0.92)
PAPER = (0.98, 0.97, 0.95)

NAVY = (0.10, 0.20, 0.36)
DEEP = (0.06, 0.13, 0.25)
CORAL = (1.00, 0.42, 0.42)
SUN = (0.96, 0.64, 0.38)
LEAF = (0.18, 0.42, 0.31)
SKY = (0.36, 0.62, 0.82)
SAND = (0.96, 0.93, 0.86)
LILAC = (0.55, 0.49, 0.78)
ROSE = (0.92, 0.55, 0.62)
TEAL = (0.16, 0.55, 0.58)
GOLD = (0.85, 0.69, 0.32)


class PDF:
    def __init__(self):
        self.pages = []          # list of content stream bytes
        self._cs = []            # current page operations
        self.y = PAGE_H - MARGIN_T
        self.page_no = 0
        self._on_page_start = None

    # ---------- low-level emit ----------
    def _op(self, s):
        self._cs.append(s)

    def _set_fill(self, c):
        self._op(f"{c[0]:.3f} {c[1]:.3f} {c[2]:.3f} rg")

    def _set_stroke(self, c):
        self._op(f"{c[0]:.3f} {c[1]:.3f} {c[2]:.3f} RG")

    # ---------- pages ----------
    def new_page(self, draw_chrome=True):
        if self._cs:
            self.pages.append("\n".join(self._cs).encode("latin-1", "replace"))
        self._cs = []
        self.page_no += 1
        self.y = PAGE_H - MARGIN_T
        if draw_chrome and self._on_page_start:
            self._on_page_start(self)

    def ensure_space(self, h):
        if self.y - h < MARGIN_B:
            self.new_page()

    # ---------- shapes ----------
    def rect(self, x, y, w, h, fill=None, stroke=None, lw=1.0, radius=0):
        if radius <= 0:
            if fill is not None:
                self._set_fill(fill)
            if stroke is not None:
                self._set_stroke(stroke)
                self._op(f"{lw:.2f} w")
            self._op(f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re")
            if fill is not None and stroke is not None:
                self._op("B")
            elif fill is not None:
                self._op("f")
            elif stroke is not None:
                self._op("S")
        else:
            self.rounded_rect(x, y, w, h, radius, fill, stroke, lw)

    def rounded_rect(self, x, y, w, h, r, fill=None, stroke=None, lw=1.0):
        if fill is not None:
            self._set_fill(fill)
        if stroke is not None:
            self._set_stroke(stroke)
            self._op(f"{lw:.2f} w")
        # bezier corners
        c = 0.5523 * r
        self._op(f"{x + r:.2f} {y:.2f} m")
        self._op(f"{x + w - r:.2f} {y:.2f} l")
        self._op(f"{x + w - r + c:.2f} {y:.2f} {x + w:.2f} {y + r - c:.2f} {x + w:.2f} {y + r:.2f} c")
        self._op(f"{x + w:.2f} {y + h - r:.2f} l")
        self._op(f"{x + w:.2f} {y + h - r + c:.2f} {x + w - r + c:.2f} {y + h:.2f} {x + w - r:.2f} {y + h:.2f} c")
        self._op(f"{x + r:.2f} {y + h:.2f} l")
        self._op(f"{x + r - c:.2f} {y + h:.2f} {x:.2f} {y + h - r + c:.2f} {x:.2f} {y + h - r:.2f} c")
        self._op(f"{x:.2f} {y + r:.2f} l")
        self._op(f"{x:.2f} {y + r - c:.2f} {x + r - c:.2f} {y:.2f} {x + r:.2f} {y:.2f} c")
        if fill is not None and stroke is not None:
            self._op("b")
        elif fill is not None:
            self._op("f")
        elif stroke is not None:
            self._op("s")

    def circle(self, cx, cy, r, fill=None, stroke=None, lw=1.0):
        c = 0.5523 * r
        if fill is not None:
            self._set_fill(fill)
        if stroke is not None:
            self._set_stroke(stroke)
            self._op(f"{lw:.2f} w")
        self._op(f"{cx + r:.2f} {cy:.2f} m")
        self._op(f"{cx + r:.2f} {cy + c:.2f} {cx + c:.2f} {cy + r:.2f} {cx:.2f} {cy + r:.2f} c")
        self._op(f"{cx - c:.2f} {cy + r:.2f} {cx - r:.2f} {cy + c:.2f} {cx - r:.2f} {cy:.2f} c")
        self._op(f"{cx - r:.2f} {cy - c:.2f} {cx - c:.2f} {cy - r:.2f} {cx:.2f} {cy - r:.2f} c")
        self._op(f"{cx + c:.2f} {cy - r:.2f} {cx + r:.2f} {cy - c:.2f} {cx + r:.2f} {cy:.2f} c")
        if fill is not None and stroke is not None:
            self._op("b")
        elif fill is not None:
            self._op("f")
        elif stroke is not None:
            self._op("s")

    def line(self, x1, y1, x2, y2, color=INK, lw=1.0):
        self._set_stroke(color)
        self._op(f"{lw:.2f} w")
        self._op(f"{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S")

    def arrow(self, x1, y1, x2, y2, color=INK, lw=1.4, head=6):
        self.line(x1, y1, x2, y2, color, lw)
        ang = math.atan2(y2 - y1, x2 - x1)
        ax1 = x2 - head * math.cos(ang - 0.5)
        ay1 = y2 - head * math.sin(ang - 0.5)
        ax2 = x2 - head * math.cos(ang + 0.5)
        ay2 = y2 - head * math.sin(ang + 0.5)
        self._set_fill(color)
        self._op(f"{x2:.2f} {y2:.2f} m {ax1:.2f} {ay1:.2f} l {ax2:.2f} {ay2:.2f} l h f")

    def polygon(self, pts, fill=None, stroke=None, lw=1.0):
        if not pts:
            return
        if fill is not None:
            self._set_fill(fill)
        if stroke is not None:
            self._set_stroke(stroke)
            self._op(f"{lw:.2f} w")
        self._op(f"{pts[0][0]:.2f} {pts[0][1]:.2f} m")
        for x, y in pts[1:]:
            self._op(f"{x:.2f} {y:.2f} l")
        self._op("h")
        if fill is not None and stroke is not None:
            self._op("b")
        elif fill is not None:
            self._op("f")
        elif stroke is not None:
            self._op("s")

    # ---------- text ----------
    def text(self, x, y, s, font="F1", size=11, color=INK):
        if not s:
            return
        self._set_fill(color)
        self._op("BT")
        self._op(f"/{font} {size:.2f} Tf")
        self._op(f"{x:.2f} {y:.2f} Td")
        self._op(f"({_escape(s)}) Tj")
        self._op("ET")

    def text_centered(self, cx, y, s, font="F1", size=11, color=INK):
        w = text_width(s, size)
        self.text(cx - w / 2, y, s, font, size, color)

    def text_right(self, rx, y, s, font="F1", size=11, color=INK):
        w = text_width(s, size)
        self.text(rx - w, y, s, font, size, color)

    # ---------- layout helpers ----------
    def wrap(self, text, size, max_w, font="F1"):
        # Word-wrap into list of lines (preserving paragraphs separated by \n).
        out = []
        for para in text.split("\n"):
            words = para.split(" ")
            line = ""
            for word in words:
                trial = word if not line else line + " " + word
                if text_width(trial, size) <= max_w:
                    line = trial
                else:
                    if line:
                        out.append(line)
                    # If a single word is wider than max_w, hard-break by chars
                    if text_width(word, size) > max_w:
                        cur = ""
                        for ch in word:
                            if text_width(cur + ch, size) <= max_w:
                                cur += ch
                            else:
                                out.append(cur)
                                cur = ch
                        line = cur
                    else:
                        line = word
            out.append(line)
        return out

    def paragraph(self, text, size=10.5, color=INK_SOFT, font="F1",
                  leading=1.45, gap_after=8, x=None, w=None, align="justify",
                  first_indent=0):
        if x is None:
            x = MARGIN_L
        if w is None:
            w = CONTENT_W
        lh = size * leading
        lines = self.wrap(text, size, w - first_indent, font)
        # second-line wrap (without indent) - re-wrap properly
        if first_indent > 0 and lines:
            # Re-wrap manually: first line uses w - first_indent; rest use w.
            words = text.replace("\n", " ").split(" ")
            new_lines = []
            line = ""
            limit = w - first_indent
            for word in words:
                trial = word if not line else line + " " + word
                if text_width(trial, size) <= limit:
                    line = trial
                else:
                    new_lines.append(line)
                    line = word
                    limit = w
            if line:
                new_lines.append(line)
            lines = new_lines
        for idx, ln in enumerate(lines):
            self.ensure_space(lh)
            xx = x + (first_indent if idx == 0 else 0)
            ww = w - (first_indent if idx == 0 else 0)
            if align == "center":
                self.text_centered(x + w / 2, self.y - size, ln, font, size, color)
            elif align == "right":
                self.text_right(x + w, self.y - size, ln, font, size, color)
            elif align == "justify" and idx < len(lines) - 1 and " " in ln:
                # justify: distribute extra space among gaps
                words = ln.split(" ")
                total_w = sum(text_width(wd, size) for wd in words)
                gaps = len(words) - 1
                if gaps > 0:
                    extra = (ww - total_w) / gaps
                    # cap extra to avoid stretched-out look
                    if extra > size * 0.45:
                        extra = size * 0.45
                        # fall back to left-align by drawing normally
                        self.text(xx, self.y - size, ln, font, size, color)
                    else:
                        cx = xx
                        for wd in words:
                            self.text(cx, self.y - size, wd, font, size, color)
                            cx += text_width(wd, size) + extra
                else:
                    self.text(xx, self.y - size, ln, font, size, color)
            else:
                self.text(xx, self.y - size, ln, font, size, color)
            self.y -= lh
        self.y -= gap_after

    def heading(self, text, level=1, color=None, top_gap=10, bottom_gap=8):
        sizes = {1: 26, 2: 18, 3: 13.5, 4: 11.5}
        fonts = {1: "F2", 2: "F2", 3: "F2", 4: "F2"}
        if color is None:
            color = NAVY if level <= 2 else INK
        size = sizes.get(level, 12)
        font = fonts.get(level, "F2")
        lh = size * 1.18
        self.ensure_space(lh + top_gap + bottom_gap + 6)
        self.y -= top_gap
        # word-wrap heading too
        lines = self.wrap(text, size, CONTENT_W, font)
        for ln in lines:
            self.text(MARGIN_L, self.y - size, ln, font, size, color)
            self.y -= lh
        self.y -= bottom_gap

    def kicker(self, text, color=CORAL):
        self.ensure_space(18)
        self.text(MARGIN_L, self.y - 9, text.upper(), "F2", 8.5, color)
        self.y -= 18

    def rule(self, color=HAIR, lw=0.6, gap=10):
        self.ensure_space(gap * 2)
        self.line(MARGIN_L, self.y - 1, MARGIN_L + CONTENT_W, self.y - 1, color, lw)
        self.y -= gap

    def pull_quote(self, text, color=NAVY):
        # An indented italicized blockquote with a left bar
        size = 13
        leading = 1.5
        lines = self.wrap(text, size, CONTENT_W - 30, "F3")
        h = len(lines) * size * leading + 10
        self.ensure_space(h + 14)
        x = MARGIN_L + 4
        bar_top = self.y
        # left bar
        self.rect(x, self.y - h, 3, h, fill=color)
        cy = self.y - 4
        for ln in lines:
            self.text(x + 16, cy - size, ln, "F3", size, color)
            cy -= size * leading
        self.y -= h + 10

    def callout(self, title, body, accent=CORAL):
        size = 10.5
        lh = size * 1.45
        body_lines = self.wrap(body, size, CONTENT_W - 28, "F1")
        title_h = 16
        body_h = len(body_lines) * lh + 6
        h = title_h + body_h + 14
        self.ensure_space(h + 10)
        y_top = self.y
        self.rounded_rect(MARGIN_L, y_top - h, CONTENT_W, h, 6,
                          fill=PAPER, stroke=HAIR, lw=0.8)
        # accent strip
        self.rect(MARGIN_L, y_top - h, 4, h, fill=accent)
        self.text(MARGIN_L + 14, y_top - 16, title, "F2", 11, accent)
        cy = y_top - 16 - 8
        for ln in body_lines:
            self.text(MARGIN_L + 14, cy - size, ln, "F1", size, INK)
            cy -= lh
        self.y -= h + 10

    # ---------- save ----------
    def save(self, filename, title="Document", author="Voyajo", subject=""):
        if self._cs:
            self.pages.append("\n".join(self._cs).encode("latin-1", "replace"))
        objects = []   # list of bytes (object body, without "N 0 obj ... endobj")
        # We will assign object numbers in order of creation.
        # Layout:
        # 1: Catalog
        # 2: Pages root
        # 3..3+n-1: each Page
        # then Page contents, fonts, info
        n_pages = len(self.pages)
        catalog_id = 1
        pages_id = 2
        page_ids = list(range(3, 3 + n_pages))
        content_ids = list(range(3 + n_pages, 3 + 2 * n_pages))
        font_f1_id = 3 + 2 * n_pages
        font_f2_id = font_f1_id + 1
        font_f3_id = font_f2_id + 1
        info_id = font_f3_id + 1

        kids = " ".join(f"{pid} 0 R" for pid in page_ids)
        catalog = f"<< /Type /Catalog /Pages {pages_id} 0 R >>"
        pages_root = (f"<< /Type /Pages /Kids [{kids}] /Count {n_pages} "
                      f"/MediaBox [0 0 {PAGE_W} {PAGE_H}] >>")

        page_objs = []
        for i, pid in enumerate(page_ids):
            cid = content_ids[i]
            page_objs.append(
                f"<< /Type /Page /Parent {pages_id} 0 R "
                f"/Resources << /Font << /F1 {font_f1_id} 0 R "
                f"/F2 {font_f2_id} 0 R /F3 {font_f3_id} 0 R >> >> "
                f"/Contents {cid} 0 R >>"
            )

        content_objs = []
        for stream in self.pages:
            compressed = zlib.compress(stream)
            header = f"<< /Length {len(compressed)} /Filter /FlateDecode >>\nstream\n".encode("latin-1")
            tail = b"\nendstream"
            content_objs.append((header, compressed, tail))

        font_f1 = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
        font_f2 = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"
        font_f3 = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique /Encoding /WinAnsiEncoding >>"

        info = (f"<< /Title ({_escape(title)}) /Author ({_escape(author)}) "
                f"/Subject ({_escape(subject)}) /Creator (Kiro Pure-PDF) >>")

        # ---------- assemble ----------
        out = bytearray()
        out += b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"  # binary marker
        offsets = [0]  # offsets[obj_id] -> byte offset

        def write_obj(obj_id, body_bytes):
            while len(offsets) <= obj_id:
                offsets.append(0)
            offsets[obj_id] = len(out)
            out.extend(f"{obj_id} 0 obj\n".encode("latin-1"))
            if isinstance(body_bytes, tuple):
                out.extend(body_bytes[0])
                out.extend(body_bytes[1])
                out.extend(body_bytes[2])
            elif isinstance(body_bytes, bytes):
                out.extend(body_bytes)
            else:
                out.extend(body_bytes.encode("latin-1"))
            out.extend(b"\nendobj\n")

        write_obj(catalog_id, catalog)
        write_obj(pages_id, pages_root)
        for pid, body in zip(page_ids, page_objs):
            write_obj(pid, body)
        for cid, body in zip(content_ids, content_objs):
            write_obj(cid, body)
        write_obj(font_f1_id, font_f1)
        write_obj(font_f2_id, font_f2)
        write_obj(font_f3_id, font_f3)
        write_obj(info_id, info)

        xref_offset = len(out)
        n_objs = info_id + 1
        out.extend(f"xref\n0 {n_objs}\n".encode("latin-1"))
        out.extend(b"0000000000 65535 f \n")
        for i in range(1, n_objs):
            out.extend(f"{offsets[i]:010d} 00000 n \n".encode("latin-1"))
        out.extend(
            f"trailer\n<< /Size {n_objs} /Root {catalog_id} 0 R /Info {info_id} 0 R >>\n".encode("latin-1")
        )
        out.extend(f"startxref\n{xref_offset}\n%%EOF\n".encode("latin-1"))

        with open(filename, "wb") as f:
            f.write(out)
