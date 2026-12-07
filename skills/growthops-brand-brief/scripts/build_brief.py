#!/usr/bin/env python3
"""NINA Brand Brief builder -> .xlsx (Google Sheets ready, NINA identity, gridlines off).
Usage: python3 build_brief.py spec.json out.xlsx
Language: spec["brand"]["lang"] = "vi" (Vietnamese, English industry terms kept) | "en" (full English) | "bi" (both).
"""
import json, sys, os, math, glob, subprocess
from PIL import Image, ImageDraw, ImageFont
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.drawing.image import Image as XImg
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont

# ---------- NINA tokens ----------
RED, DRED, MRED, PINK, BLUSH = "E60012", "B3151B", "EE515D", "FBE3E3", "FEF4F5"
GREY, MGREY, SUB, INK, WHITE, LINE = "F0F0F0", "A0A0A0", "6B6B6B", "111111", "FFFFFF", "E2E2E2"
FN = "Be Vietnam Pro"
LANG = "vi"

def lb(vi, en, sep=" · "):
    """label in the chosen language; bilingual mode joins both"""
    if LANG == "en": return en
    if LANG == "vi": return vi
    return vi if vi == en else f"{vi}{sep}{en}"

def T(x):
    if isinstance(x, dict):
        return (x.get("en") if LANG == "en" else x.get("vi")) or x.get("vi") or x.get("en") or ""
    return x or ""

def bi(x):
    """cell text: one language, or VI + small grey italic EN in bilingual mode"""
    if LANG != "bi" or not isinstance(x, dict) or not x.get("en"):
        return T(x)
    return CellRichText(TextBlock(InlineFont(rFont=FN, sz=10, color=INK), x.get("vi", "")),
                        TextBlock(InlineFont(rFont=FN, sz=9, i=True, color=SUB), "\n" + x["en"]))

def plain(x):
    if LANG == "bi" and isinstance(x, dict) and x.get("en"):
        return x.get("vi", "") + "\n" + x["en"]
    return T(x)

def layers():
    return {"pov": (lb("GÓC NHÌN NINA", "NINA POV", "\n"), RED, WHITE),
            "diag": (lb("KHAI THÁC", "DIAGNOSE", "\n"), INK, WHITE),
            "sol": (lb("GIẢI PHÁP", "SOLUTION", "\n"), PINK, DRED),
            "kpi": ("KPI", GREY, INK)}

def tiers():
    return {"must": ("MUST-HAVE\n" + lb("Nền tảng bắt buộc", "Core scope", " / "), RED, WHITE),
            "should": ("SHOULD-HAVE\n" + lb("Tăng tốc tăng trưởng", "Growth accelerator", " / "), MRED, WHITE),
            "nice": ("NICE-TO-HAVE\n" + lb("Tạo khác biệt", "Differentiator", " / "), PINK, DRED)}

def dv_list(vi, en):
    items = vi if LANG == "vi" else en if LANG == "en" else [f"{a} · {b}" if a != b else a for a, b in zip(vi, en)]
    return '"' + ",".join(items) + '"', items[0]

# ---------- fonts for images ----------
FDIR = os.path.expanduser("~/.cache/nina-fonts")

def ensure_fonts():
    want = {k: f"{FDIR}/{k}.ttf" for k in ["bvp-400", "bvp-700", "unb-700"]}
    if all(os.path.exists(p) for p in want.values()):
        return want
    os.makedirs(FDIR, exist_ok=True)
    try:
        subprocess.run(["npm", "pack", "@fontsource/be-vietnam-pro", "@fontsource/unbounded"], cwd=FDIR,
                       capture_output=True, timeout=120)
        for t in glob.glob(f"{FDIR}/*.tgz"):
            subprocess.run(["tar", "xzf", t, "--one-top-level"], cwd=FDIR, capture_output=True)
        from fontTools.ttLib import TTFont
        from fontTools.merge import Merger
        for key, fam, w in [("bvp-400", "be-vietnam-pro", "400"), ("bvp-700", "be-vietnam-pro", "700"),
                            ("unb-700", "unbounded", "700")]:
            parts = []
            for sub in ["latin", "latin-ext", "vietnamese"]:
                src = glob.glob(f"{FDIR}/**/{fam}-{sub}-{w}-normal.woff", recursive=True)[0]
                f = TTFont(src); f.flavor = None
                q = f"{FDIR}/{fam}-{sub}-{w}.ttf"; f.save(q); parts.append(q)
            Merger().merge(parts).save(want[key])
    except Exception as e:  # fallback: Inter / DejaVu
        print("font fallback:", e)
        fb = (glob.glob("/usr/share/fonts/**/Inter-Regular.otf", recursive=True) +
              glob.glob("/usr/share/fonts/**/DejaVuSans.ttf", recursive=True))[0]
        fbb = (glob.glob("/usr/share/fonts/**/Inter-Bold.otf", recursive=True) +
               glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf", recursive=True))[0]
        return {"bvp-400": fb, "bvp-700": fbb, "unb-700": fbb}
    return want

F = None
def font(k, s): return ImageFont.truetype(F[k], s)

def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def wrap(d, text, fnt, maxw):
    text = str(text).replace("≥", ">=" if LANG == "en" else "từ ").replace("≤", "<=" if LANG == "en" else "tối đa ").replace("  ", " ")
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if d.textlength(t, font=fnt) <= maxw: line = t
            else:
                if line: out.append(line)
                line = w
        out.append(line)
    return out

def text_block(d, xy, text, fnt, fill, maxw, gap=4):
    x, y = xy
    for ln in wrap(d, text, fnt, maxw):
        d.text((x, y), ln, font=fnt, fill=fill); y += fnt.size + gap
    return y

def save_png(im, path, colors=24):
    im = im.convert("RGB").quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    im.save(path, optimize=True); return path

# ---------- illustrations ----------
def img_banner(path, kicker, title, sub, w=1400, h=250):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.ellipse((w - 330, -260, w + 330, 400), fill=hexc(RED))
    d.text((48, 40), kicker.upper(), font=font("bvp-700", 22), fill=hexc(RED))
    d.text((48, 78), title, font=font("unb-700", 52), fill=hexc(INK))
    text_block(d, (48, 160), sub, font("bvp-400", 22), hexc(SUB), w - 520)
    d.rectangle((48, h - 14, 48 + 64, h - 9), fill=hexc(RED))
    d.text((w - 250, 100), "NINA", font=font("unb-700", 44), fill="white")
    d.text((w - 250, 156), "ECOM CENTER", font=font("bvp-700", 20), fill="white")
    return save_png(im, path)

def img_tree(path, focus, w=1400, h=440):
    """NMV driver tree. focus: node keys to highlight (traffic, cvr, aov, return, margin, cost)."""
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    b7, b4, u = font("bvp-700", 24), font("bvp-400", 18), font("unb-700", 30)
    d.text((40, 24), lb("CÂY CHẨN ĐOÁN", "DIAGNOSTIC TREE"), font=font("bvp-700", 20), fill=hexc(RED))
    def box(x, y, bw, bh, key, t1, t2):
        hot = key in focus
        d.rounded_rectangle((x, y, x + bw, y + bh), 16, fill=hexc(RED if hot else GREY), outline=hexc(RED), width=0 if hot else 2)
        c1, c2 = ("white", "white") if hot else (hexc(INK), hexc(SUB))
        d.text((x + 18, y + 14), t1, font=b7, fill=c1)
        text_block(d, (x + 18, y + 50), t2, b4, c2, bw - 30)
    box(40, 70, 300, 120, "nmv", "NMV", lb("Doanh số sau hủy/hoàn", "Net sales after returns"))
    d.text((356, 108), "=", font=u, fill=hexc(INK))
    nodes = [("traffic", "Traffic", lb("Lượt truy cập gian hàng", "Store visits")),
             ("cvr", "CVR", lb("Tỷ lệ chuyển đổi", "Conversion rate")),
             ("aov", "AOV", lb("Giá trị đơn trung bình", "Average order value")),
             ("return", lb("1 − Hủy/hoàn", "1 − Returns"), lb("Tỷ lệ đơn thành công", "Fulfilled order rate"))]
    x = 400
    for i, (k, a, b) in enumerate(nodes):
        box(x, 70, 210, 120, k, a, b)
        if i < 3: d.text((x + 220, 108), "×", font=u, fill=hexc(INK))
        x += 250
    box(40, 250, 300, 120, "profit", lb("Lợi nhuận gia tăng", "Incremental profit"), lb("Phần lợi nhuận NINA tạo thêm", "Additional profit generated by NINA"))
    d.text((356, 288), "=", font=u, fill=hexc(INK))
    box(400, 250, 210, 120, "nmv2", "NMV", "")
    d.text((620, 288), "×", font=u, fill=hexc(INK))
    box(650, 250, 250, 120, "margin", lb("Biên lãi", "Margin"), lb("Sau giá vốn, phí sàn", "After COGS, platform fees"))
    d.text((910, 288), "−", font=u, fill=hexc(INK))
    box(950, 250, 400, 120, "cost", "CIR", lb("Phí dịch vụ, media và creator trên NMV", "Service, media and creator costs as a share of NMV"))
    d.text((40, 400), lb("Ô đỏ: điểm nghẽn theo giả thuyết của NINA, cần Brand xác nhận", "Red: bottlenecks hypothesised by NINA, pending brand confirmation"),
           font=font("bvp-400", 18), fill=hexc(SUB))
    return save_png(im, path)

def img_pillars(path, pillars, w=1400, h=520):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.text((40, 24), lb("KIẾN TRÚC TĂNG TRƯỞNG", "GROWTH ARCHITECTURE"), font=font("bvp-700", 20), fill=hexc(RED))
    d.ellipse((30, 60, 960, 500), outline=hexc(MGREY), width=2)
    fills = [DRED, RED, MRED, PINK, BLUSH]; y = 100
    for i, p in enumerate(pillars):
        bw = 520 + i * 70; x = 495 - bw // 2; bh = 64
        f = fills[min(i, len(fills) - 1)]; c = "white" if f in (DRED, RED, MRED) else hexc(DRED)
        d.rounded_rectangle((x, y, x + bw, y + bh), 14, fill=hexc(f))
        d.text((x + 22, y + 8), T(p["name"]), font=font("bvp-700", 22), fill=c)
        d.text((x + 22, y + 36), wrap(d, T(p.get("role", "")), font("bvp-400", 16), bw - 140)[0], font=font("bvp-400", 16), fill=c)
        if p.get("share"):
            s = p["share"]; d.text((x + bw - 22 - d.textlength(s, font=font("unb-700", 26)), y + 16), s, font=font("unb-700", 26), fill=c)
        y += bh + 12
    text_block(d, (1000, 120), lb("NGUYÊN TẮC", "RULES"), font("bvp-700", 20), hexc(RED), 370)
    text_block(d, (1000, 160), lb("• Từ tháng thứ 4, không creator nào vượt 10% GMV\n• Mỗi trụ có trần CIR riêng\n• Ngân sách được phân bổ lại hằng tuần về trụ có CIR thấp",
                                  "• From month 4, no creator exceeds 10% of GMV\n• Each pillar has its own CIR cap\n• Budget is reallocated weekly to the lowest-CIR pillar"),
               font("bvp-400", 19), hexc(INK), 370, gap=8)
    text_block(d, (1000, 400), lb("Tỷ trọng mang tính minh họa, sẽ điều chỉnh theo dữ liệu thực tế của Brand", "Shares are illustrative and will be calibrated to the brand's actual data"),
               font("bvp-400", 15), hexc(SUB), 370)
    return save_png(im, path)

def img_timeline(path, phases, w=1400, h=360):
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.text((40, 24), lb("LỘ TRÌNH & CỔNG ĐÁNH GIÁ", "ROADMAP & GATES"), font=font("bvp-700", 20), fill=hexc(RED))
    n = len(phases); seg = (w - 80) / n; y = 120
    d.line((40, y, w - 40, y), fill=hexc(RED), width=4)
    for i, p in enumerate(phases):
        x = 40 + seg * i; r = 13; filled = p.get("key", i == n - 1)
        d.ellipse((x + 10 - r, y - r, x + 10 + r, y + r), fill=hexc(RED) if filled else "white", outline=hexc(RED), width=4)
        d.text((x, 60), T(p.get("time", "")), font=font("bvp-700", 18), fill=hexc(SUB))
        d.text((x, 150), T(p["name"]).upper(), font=font("bvp-700", 22), fill=hexc(INK))
        yy = text_block(d, (x, 184), T(p.get("focus", "")), font("bvp-400", 16), hexc(SUB), seg - 30)
        gy = max(yy + 6, 262)
        d.rounded_rectangle((x, gy, x + seg - 24, gy + 70), 12, fill=hexc(BLUSH), outline=hexc(PINK))
        text_block(d, (x + 12, gy + 8), lb("Cổng: ", "Gate: ") + T(p.get("gate", "")), font("bvp-700", 15), hexc(DRED), seg - 50, gap=3)
    return save_png(im, path)

def img_pyramid(path, S=None, w=1400, h=420):
    """Service tiers. Text per tier: spec["pyramid"][tier] if given, else service names from spec["packages"]."""
    im = Image.new("RGB", (w, h), "white"); d = ImageDraw.Draw(im)
    d.text((40, 24), lb("MỨC GÓI DỊCH VỤ", "SERVICE TIERS"), font=font("bvp-700", 20), fill=hexc(RED))
    S = S or {}
    lead = {"must": lb("Nền tảng bắt buộc: ", "Core scope: "), "should": lb("Tăng tốc: ", "Accelerators: "),
            "nice": lb("Tạo khác biệt: ", "Differentiators: ")}
    generic = {"must": lb("vận hành gian hàng, livestream hằng ngày, content, affiliate, kiểm soát P&L",
                          "store operations, daily livestream, content, affiliate, P&L control"),
               "should": lb("ads, cộng đồng riêng, Megalive, kênh vệ tinh", "ads, brand community, Megalive, satellite channels"),
               "nice": lb("O2O, AI, Academy, CRM", "O2O, AI, Academy, CRM")}
    def tier_text(k):
        custom = (S.get("pyramid") or {}).get(k)
        if custom: return T(custom)
        names = [T(p.get("short") or p["service"]) for p in S.get("packages", []) if p.get("tier") == k]
        return lead[k] + ("; ".join(names) if names else generic[k])
    rows = [("nice", "Nice-to-have"), ("should", "Should-have"), ("must", "Must-have")]
    cx = 430; fills = {"must": RED, "should": MRED, "nice": PINK}; f20 = font("bvp-400", 18)
    for i, (k, a) in enumerate(rows):
        y0, y1 = 70 + i * 110, 70 + (i + 1) * 110 - 8
        h0, h1 = 60 + i * 120, 60 + (i + 1) * 120
        d.polygon([(cx - h0, y0), (cx + h0, y0), (cx + h1, y1), (cx - h1, y1)], fill=hexc(fills[k]))
        c = "white" if k != "nice" else hexc(DRED)
        tw = d.textlength(a, font=font("bvp-700", 22)); d.text((cx - tw / 2, y0 + 36), a, font=font("bvp-700", 22), fill=c)
        d.line((cx + h1 + 14, y0 + 50, 880, y0 + 50), fill=hexc(MGREY), width=2)
        lines = wrap(d, tier_text(k), f20, 480)
        if len(lines) > 4: lines = lines[:4]; lines[-1] = lines[-1].rstrip(" ,;") + " …"
        yy = y0 + 50 - (len(lines) * (f20.size + 4)) / 2
        for ln in lines:
            d.text((900, yy), ln, font=f20, fill=hexc(INK)); yy += f20.size + 4
    return save_png(im, path)

# ---------- sheet helpers ----------
thin = Side(style="thin", color=LINE)
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
BOT = Border(bottom=Side(style="thin", color=LINE))
_in = Side(style="thin", color=MGREY)
BOXIN = Border(left=_in, right=_in, top=_in, bottom=_in)

def setw(ws, widths):
    for col, wd in widths.items(): ws.column_dimensions[col].width = wd

def cell(ws, ref, val, size=10, bold=False, color=INK, fill=None, h="left", v="top", wrap=True, italic=False, border=None):
    c = ws[ref]; c.value = val
    c.font = Font(name=FN, size=size, bold=bold, color=color, italic=italic)
    c.alignment = Alignment(horizontal=h, vertical=v, wrap_text=wrap)
    if fill: c.fill = PatternFill("solid", fgColor=fill)
    if border: c.border = border
    return c

def fill_row(ws, row, c1, c2, color):
    for ci in range(c1, c2 + 1): ws.cell(row=row, column=ci).fill = PatternFill("solid", fgColor=color)

def est_h(texts_widths, line=13.5, pad=10):
    lines = 1
    for txt, wd in texts_widths:
        if not txt: continue
        n = sum(max(1, math.ceil(len(p) / max(wd * 1.15, 1))) for p in str(txt).split("\n"))
        lines = max(lines, n)
    return min(409, lines * line + pad)

def sheet_base(wb, title, widths):
    ws = wb.create_sheet(title); ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = RED; ws.column_dimensions["A"].width = 2.5
    setw(ws, widths); return ws

def heads(ws, r, cols):
    for col, (vi, en) in cols:
        cell(ws, f"{col}{r}", lb(vi, en, "\n"), 9, True, WHITE, INK, "left", "center")
    ws.row_dimensions[r].height = 34 if LANG == "bi" else 24

def header(ws, last_col, kicker, title, sub, row=2):
    cell(ws, f"B{row}", kicker.upper(), 9, True, RED, wrap=False)
    cell(ws, f"B{row+1}", title, 18, True, INK, wrap=False)
    cell(ws, f"B{row+2}", sub, 10, False, SUB, wrap=False, italic=True)
    for ci in range(2, last_col + 1):
        ws.cell(row=row + 3, column=ci).border = Border(bottom=Side(style="medium", color=RED))
    ws.row_dimensions[row + 1].height = 30
    return row + 5

def place(ws, png, anchor, width_px):
    img = XImg(png); r = width_px / img.width; img.width = int(img.width * r); img.height = int(img.height * r)
    ws.add_image(img, anchor); return img.height

def reserve(ws, start_row, px_height):
    rows = math.ceil(px_height / 20) + 1
    for r in range(start_row, start_row + rows): ws.row_dimensions[r].height = 15
    return start_row + rows

def footer(ws, row, brand):
    cell(ws, f"B{row}", f"NINA Ecom Center × {brand} · Confidential", 8, False, MGREY, wrap=False, italic=True)

def status_dv(ws):
    f, first = dv_list(["Chưa trả lời", "Đã trả lời", "Cần trao đổi"], ["Open", "Answered", "Discuss"])
    dv = DataValidation(type="list", formula1=f, allow_blank=True); ws.add_data_validation(dv); return dv, first

# ---------- tabs ----------
def tab_guide(wb, S, imgs):
    b = S["brand"]["name"]; ws = wb.active; ws.title = lb("00 HƯỚNG DẪN", "00 GUIDE")
    ws.sheet_view.showGridLines = False; ws.sheet_properties.tabColor = RED
    setw(ws, {"A": 2.5, "B": 24, "C": 40, "D": 40, "E": 40})
    h = place(ws, imgs["banner"], "B2", 1180); r = reserve(ws, 2, h)
    cell(ws, f"B{r}", lb("MỤC ĐÍCH", "PURPOSE"), 9, True, RED); r += 1
    ws.merge_cells(f"B{r}:E{r}"); cell(ws, f"B{r}", bi(S["meta"]["purpose"]))
    ws.row_dimensions[r].height = est_h([(plain(S["meta"]["purpose"]), 140)]); r += 2
    cell(ws, f"B{r}", lb("4 LOẠI CÂU HỎI", "4 QUESTION TYPES"), 9, True, RED); r += 1
    desc = {"pov": lb("NINA nêu góc nhìn chuyên môn về bài toán. Brand xác nhận hoặc phản biện.", "NINA sets out its professional view of the problem. The brand confirms or challenges it."),
            "diag": lb("Thu thập số liệu và bối cảnh để xác định vấn đề gốc.", "Gathers data and context to identify the root cause."),
            "sol": lb("Phương án NINA đề xuất. Brand lựa chọn PA1, PA2 hoặc kết hợp.", "Options proposed by NINA. The brand selects Option 1, Option 2 or a combination."),
            "kpi": lb("Thống nhất định nghĩa và mức mục tiêu: GMV, NMV, CIR, ROI.", "Aligns definitions and target levels: GMV, NMV, CIR, ROI.")}
    for k, (name, f, fc) in layers().items():
        cell(ws, f"B{r}", name, 9, True, fc, f, "center", "center")
        ws.merge_cells(f"C{r}:E{r}"); cell(ws, f"C{r}", desc[k], v="center", border=BOT)
        ws.row_dimensions[r].height = 30 if LANG != "bi" else 34; r += 1
    r += 1
    cell(ws, f"B{r}", lb("CÁCH ĐIỀN", "HOW TO FILL IN"), 9, True, RED); r += 1
    steps = [lb("Ô xám: thông tin NINA ghi nhận từ buổi trao đổi sơ bộ. Đề nghị Brand điều chỉnh nếu chưa chính xác.", "Grey cells: information captured in the initial meeting. Please correct any inaccuracies."),
             lb("Ô hồng: định hướng đề xuất của NINA, để Brand tham khảo trước khi trả lời.", "Pink cells: NINA's recommended direction, for reference before responding."),
             lb("Ô trắng có viền: phần Brand điền. Với câu có PA1/PA2, Brand ghi cách triển khai mong muốn cho từng phương án.", "White boxed cells: brand input. Where two options are given, describe the preferred approach for each."),
             lb("Cập nhật trạng thái ở cột cuối và cung cấp số liệu tại tab 06 trước buổi workshop.", "Update the status in the last column and provide the data listed in tab 06 before the workshop.")]
    for i, s in enumerate(steps, 1):
        cell(ws, f"B{r}", f"{i:02d}", 14, True, RED, v="center")
        ws.merge_cells(f"C{r}:E{r}"); cell(ws, f"C{r}", s, v="center", border=BOT)
        ws.row_dimensions[r].height = 28 if LANG != "bi" else 34; r += 1
    r += 1
    cell(ws, f"B{r}", lb("CÁC TAB", "TABS"), 9, True, RED); r += 1
    for t, d_ in [(lb("01 TÓM TẮT", "01 SNAPSHOT"), lb("Ghi nhận ban đầu, vấn đề gốc, hai phương án", "Key observations, root cause, strategic options")),
                  ("02 BRIEF", lb("Bộ câu hỏi khai thác 7 phần", "Seven-part discovery questionnaire")),
                  ("03 KPI", lb("Định nghĩa chỉ số và mức mục tiêu", "KPI definitions and target levels")),
                  (lb("04 GÓI DỊCH VỤ", "04 SCOPE"), "Must / Should / Nice-to-have"),
                  (lb("05 LỘ TRÌNH", "05 ROADMAP"), lb("Giai đoạn, mốc chính, cổng đánh giá", "Phases, milestones and gates")),
                  (lb("06 DỮ LIỆU", "06 DATA"), lb("Danh mục số liệu cần cung cấp", "Data requirements"))]:
        cell(ws, f"B{r}", t, 10, True, INK, border=BOT); ws.merge_cells(f"C{r}:E{r}")
        cell(ws, f"C{r}", d_, 10, False, SUB, border=BOT); ws.row_dimensions[r].height = 22; r += 1
    r += 1
    m = S["meta"]
    cell(ws, f"B{r}", lb("LIÊN HỆ", "CONTACT"), 9, True, RED); r += 1
    ws.merge_cells(f"B{r}:E{r}"); cell(ws, f"B{r}", f"{T(m.get('prepared_by',''))} · {m.get('contact','')} · {m.get('date','')} · {m.get('version','v1')}", 10)
    footer(ws, r + 2, b)

def tab_snapshot(wb, S, imgs):
    b = S["brand"]["name"]; sn = S["snapshot"]
    ws = sheet_base(wb, lb("01 TÓM TẮT", "01 SNAPSHOT"), {"B": 26, "C": 46, "D": 46, "E": 24})
    r = header(ws, 5, lb("Tóm tắt", "Snapshot"), lb(f"NINA × {b}: ghi nhận ban đầu và định hướng đề xuất", f"NINA × {b}: initial observations and recommended direction"),
               lb("Đề nghị Brand xem tab này trước khi điền Brief", "Please review this tab before completing the brief"))
    def block(title, items, fillc):
        nonlocal r
        cell(ws, f"B{r}", title, 9, True, RED); r += 1
        for i, it in enumerate(items, 1):
            cell(ws, f"B{r}", f"{i:02d}", 13, True, RED)
            ws.merge_cells(f"C{r}:D{r}"); cell(ws, f"C{r}", bi(it), fill=fillc, border=BOX)
            cell(ws, f"E{r}", T(it.get("src", "")), 8, False, SUB, italic=True)
            ws.row_dimensions[r].height = est_h([(plain(it), 88)]); r += 1
        r += 1
    block(lb("NINA ĐÃ GHI NHẬN", "KEY OBSERVATIONS"), sn["heard"], GREY)
    block(lb("VẤN ĐỀ GỐC (GIẢ THUYẾT)", "ROOT CAUSE (HYPOTHESIS)"), sn["hypothesis"], BLUSH)
    h = place(ws, imgs["tree"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    cell(ws, f"B{r}", lb("HAI PHƯƠNG ÁN", "STRATEGIC OPTIONS"), 9, True, RED); r += 1
    o1, o2 = sn["options"]
    p1, p2 = lb("PA1", "Option 1"), lb("PA2", "Option 2")
    cell(ws, f"C{r}", f"{p1} · {T(o1['name'])}", 11, True, WHITE, RED, v="center")
    cell(ws, f"D{r}", f"{p2} · {T(o2['name'])}", 11, True, WHITE, INK, v="center")
    ws.row_dimensions[r].height = 30; r += 1
    for key, vi, en in [("goal", "Mục tiêu", "Goal"), ("focus", "Trọng tâm triển khai", "Focus"), ("fit", "Phù hợp khi", "Best suited when"),
                        ("tradeoff", "Đánh đổi", "Trade-off"), ("services", "Hạng mục chính", "Core services")]:
        cell(ws, f"B{r}", lb(vi, en), 10, True, DRED, PINK, v="center")
        cell(ws, f"C{r}", bi(o1.get(key, "")), border=BOX); cell(ws, f"D{r}", bi(o2.get(key, "")), border=BOX)
        ws.row_dimensions[r].height = est_h([(plain(o1.get(key, "")), 44), (plain(o2.get(key, "")), 44)]); r += 1
    cell(ws, f"B{r}", lb("Khuyến nghị của NINA", "NINA recommendation"), 10, True, WHITE, RED, v="center")
    ws.merge_cells(f"C{r}:D{r}"); cell(ws, f"C{r}", bi(sn.get("recommend", "")), fill=BLUSH, border=BOX)
    ws.row_dimensions[r].height = est_h([(plain(sn.get("recommend", "")), 90)]); r += 1
    cell(ws, f"B{r}", lb("Lựa chọn của Brand", "Brand decision"), 10, True, INK, GREY, v="center")
    cell(ws, f"C{r}", "", border=BOXIN); ws.row_dimensions[r].height = 26
    f, _ = dv_list(["PA1", "PA2", "Kết hợp", "Cần trao đổi"], ["Option 1", "Option 2", "Hybrid", "Discuss"])
    dv = DataValidation(type="list", formula1=f, allow_blank=True); ws.add_data_validation(dv); dv.add(f"C{r}")
    r += 2
    h = place(ws, imgs["pillars"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    footer(ws, r, b); ws.freeze_panes = "B7"

def tab_brief(wb, S):
    b = S["brand"]["name"]
    ws = sheet_base(wb, "02 BRIEF", {"B": 6, "C": 13, "D": 44, "E": 34, "F": 28, "G": 38, "H": 26, "I": 26, "J": 34, "K": 15})
    r = header(ws, 11, "Discovery brief", lb(f"NINA × {b}: bộ câu hỏi khai thác", f"NINA × {b}: discovery questionnaire"),
               lb("Hiện trạng → mô hình kinh doanh → gốc vấn đề → giải pháp → KPI → gói dịch vụ → vận hành",
                  "Current state → business model → root cause → solution → KPI → scope → governance"))
    p1, p2 = lb("PA1", "Option 1"), lb("PA2", "Option 2")
    heads(ws, r, [("B", ("#", "#")), ("C", ("Loại câu hỏi", "Type")), ("D", ("Câu hỏi", "Question")), ("E", ("Vì sao NINA hỏi", "Why we ask")),
                  ("F", ("Brand đã chia sẻ", "What we know")), ("G", ("Định hướng của NINA", "NINA's direction")),
                  ("H", (f"Brand trả lời · PA1", f"Brand answer · Option 1")), ("I", (f"Brand trả lời · PA2", f"Brand answer · Option 2")),
                  ("J", ("Thông tin cần bổ sung & bước tiếp theo", "Additional input & next step")), ("K", ("Trạng thái", "Status"))])
    hdr = r; r += 1
    dv, first = status_dv(ws); L = layers()
    for sec in S["sections"]:
        ws.merge_cells(f"B{r}:K{r}")
        cell(ws, f"B{r}", f"{lb('PHẦN', 'PART')} {sec['code']} · {T(sec['title']).upper()}", 11, True, WHITE, RED, v="center")
        fill_row(ws, r, 2, 11, RED); ws.row_dimensions[r].height = 26; r += 1
        if sec.get("intro"):
            ws.merge_cells(f"B{r}:K{r}"); cell(ws, f"B{r}", bi(sec["intro"]), fill=BLUSH)
            fill_row(ws, r, 2, 11, BLUSH); ws.row_dimensions[r].height = est_h([(plain(sec["intro"]), 250)]); r += 1
        for q in sec["questions"]:
            name, f, fc = L[q["layer"]]
            cell(ws, f"B{r}", q["id"], 10, True, RED)
            cell(ws, f"C{r}", name, 8, True, fc, f, "center", "center")
            cell(ws, f"D{r}", bi(q["q"]), border=BOT)
            cell(ws, f"E{r}", bi(q.get("why", "")), 9, color=SUB, border=BOT)
            cell(ws, f"F{r}", bi(q.get("known", "")), 9, color=SUB, fill=GREY, border=BOX)
            cell(ws, f"G{r}", bi(q.get("suggest", "")), fill=BLUSH, border=BOX)
            if q.get("options"):
                cell(ws, f"H{r}", "", border=BOXIN); cell(ws, f"I{r}", "", border=BOXIN)
            else:
                ws.merge_cells(f"H{r}:I{r}"); cell(ws, f"H{r}", "", border=BOXIN); ws[f"I{r}"].border = BOXIN
            cell(ws, f"J{r}", bi(q.get("next", "")), 9, border=BOT)
            cell(ws, f"K{r}", first, 9, color=SUB, border=BOX, v="center"); dv.add(f"K{r}")
            ws.row_dimensions[r].height = est_h([(plain(q["q"]), 44), (plain(q.get("why", "")), 36), (plain(q.get("known", "")), 30),
                                                (plain(q.get("suggest", "")), 38), (plain(q.get("next", "")), 36)])
            r += 1
        r += 1
    footer(ws, r, b); ws.freeze_panes = f"E{hdr+1}"

def tab_kpi(wb, S):
    b = S["brand"]["name"]
    ws = sheet_base(wb, "03 KPI", {"B": 20, "C": 40, "D": 30, "E": 18, "F": 18, "G": 24, "H": 30, "I": 14})
    r = header(ws, 9, "KPI", lb(f"NINA × {b}: thống nhất định nghĩa trước khi đặt mục tiêu", f"NINA × {b}: definitions first, targets second"),
               lb("Mức NINA đưa ra là benchmark tham chiếu, không phải cam kết", "NINA levels are reference benchmarks, not commitments"))
    heads(ws, r, [("B", ("KPI", "KPI")), ("C", ("Định nghĩa", "Definition")), ("D", ("Công thức", "Formula")), ("E", ("Hiện tại", "Today")),
                  ("F", ("Mục tiêu của Brand", "Brand target")), ("G", ("Mức NINA đề xuất", "NINA benchmark")), ("H", ("Điều kiện / ghi chú", "Conditions / notes")),
                  ("I", ("Tần suất đo", "Cadence"))])
    hdr = r; r += 1
    for grp in S["kpis"]:
        ws.merge_cells(f"B{r}:I{r}"); cell(ws, f"B{r}", T(grp["group"]).upper(), 10, True, DRED, PINK, v="center")
        fill_row(ws, r, 2, 9, PINK); ws.row_dimensions[r].height = 22; r += 1
        for k in grp["items"]:
            cell(ws, f"B{r}", T(k["kpi"]), 10, True, INK, border=BOT)
            cell(ws, f"C{r}", bi(k.get("def", "")), border=BOT)
            cell(ws, f"D{r}", T(k.get("formula", "")), 9, color=SUB, border=BOT)
            cell(ws, f"E{r}", T(k.get("baseline", "")), 9, color=SUB, fill=GREY, border=BOX)
            cell(ws, f"F{r}", "", border=BOXIN)
            cell(ws, f"G{r}", bi(k.get("nina", "")), 9, fill=BLUSH, border=BOX)
            cell(ws, f"H{r}", bi(k.get("cond", "")), 9, color=SUB, border=BOT)
            cell(ws, f"I{r}", T(k.get("freq", "")), 9, color=SUB, border=BOT)
            ws.row_dimensions[r].height = est_h([(plain(k.get("def", "")), 40), (T(k.get("formula", "")), 30),
                                                (plain(k.get("nina", "")), 24), (plain(k.get("cond", "")), 30)])
            r += 1
    r += 1
    ws.merge_cells(f"B{r}:I{r}")
    cell(ws, f"B{r}", lb("Mức NINA đề xuất lấy từ các kế hoạch NINA đã làm. NINA chỉ chốt mục tiêu sau khi đối soát dữ liệu Seller Center và biên lợi nhuận của Brand.",
                         "NINA's benchmarks come from past NINA plans. Final targets are set only after reconciling the brand's Seller Center data and margins."),
         9, color=SUB, italic=True)
    ws.row_dimensions[r].height = 30
    footer(ws, r + 2, b); ws.freeze_panes = f"C{hdr+1}"

def tab_scope(wb, S, imgs):
    b = S["brand"]["name"]
    ws = sheet_base(wb, lb("04 GÓI DỊCH VỤ", "04 SCOPE"), {"B": 16, "C": 30, "D": 44, "E": 40, "F": 28, "G": 18})
    r = header(ws, 7, lb("Gói dịch vụ", "Scope"), f"NINA × {b}: Must / Should / Nice-to-have",
               lb("Brand xác nhận từng hạng mục", "The brand confirms each line item"))
    h = place(ws, imgs["pyramid"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    heads(ws, r, [("B", ("Mức", "Tier")), ("C", ("Dịch vụ", "Service")), ("D", ("Vì sao Brand cần", "Why the brand needs it")),
                  ("E", ("Tiêu chuẩn NINA", "NINA standard")), ("F", ("Sản phẩm bàn giao", "Deliverable")), ("G", ("Brand xác nhận", "Brand decision"))])
    r += 1
    f, _ = dv_list(["Đồng ý", "Cân nhắc", "Chưa cần"], ["Yes", "Maybe", "Not now"])
    dv = DataValidation(type="list", formula1=f, allow_blank=True); ws.add_data_validation(dv)
    TI = tiers()
    for p in S["packages"]:
        name, fl, fc = TI[p["tier"]]
        cell(ws, f"B{r}", name, 8, True, fc, fl, "center", "center")
        cell(ws, f"C{r}", bi(p["service"]), border=BOT); cell(ws, f"D{r}", bi(p.get("why", "")), border=BOT)
        cell(ws, f"E{r}", bi(p.get("standard", "")), 9, color=SUB, border=BOT)
        cell(ws, f"F{r}", bi(p.get("deliverable", "")), 9, color=SUB, border=BOT)
        cell(ws, f"G{r}", "", border=BOXIN, v="center"); dv.add(f"G{r}")
        ws.row_dimensions[r].height = max(34, est_h([(plain(p["service"]), 30), (plain(p.get("why", "")), 44),
                                                    (plain(p.get("standard", "")), 40), (plain(p.get("deliverable", "")), 28)]))
        r += 1
    footer(ws, r + 1, b)

def tab_roadmap(wb, S, imgs):
    b = S["brand"]["name"]
    ws = sheet_base(wb, lb("05 LỘ TRÌNH", "05 ROADMAP"), {"B": 22, "C": 16, "D": 46, "E": 40, "F": 30})
    r = header(ws, 6, lb("Lộ trình", "Roadmap"), lb(f"NINA × {b}: lộ trình và các mốc chính", f"NINA × {b}: roadmap and key milestones"),
               lb("Ngân sách chỉ mở rộng khi đạt cổng đánh giá", "Budget is released only when each gate is met"))
    h = place(ws, imgs["timeline"], f"B{r}", 1000); r = reserve(ws, r, h) + 1
    heads(ws, r, [("B", ("Giai đoạn", "Phase")), ("C", ("Thời gian", "Timing")), ("D", ("Hạng mục triển khai", "Workstreams")),
                  ("E", ("Cổng đánh giá", "Gate")), ("F", ("Đầu vào từ Brand", "Brand inputs"))])
    r += 1
    for p in S["roadmap"]:
        cell(ws, f"B{r}", bi(p["phase"]), 10, True, DRED, PINK)
        cell(ws, f"C{r}", T(p.get("time", "")), 10, True, INK, border=BOT)
        cell(ws, f"D{r}", bi(p.get("work", "")), border=BOT); cell(ws, f"E{r}", bi(p.get("gate", "")), fill=BLUSH, border=BOX)
        cell(ws, f"F{r}", bi(p.get("brand", "")), 9, color=SUB, border=BOT)
        ws.row_dimensions[r].height = est_h([(plain(p.get("work", "")), 46), (plain(p.get("gate", "")), 40), (plain(p.get("brand", "")), 30)])
        r += 1
    footer(ws, r + 1, b)

def tab_data(wb, S):
    b = S["brand"]["name"]
    ws = sheet_base(wb, lb("06 DỮ LIỆU", "06 DATA"), {"B": 6, "C": 46, "D": 44, "E": 18, "F": 16, "G": 18})
    r = header(ws, 7, lb("Dữ liệu cần cung cấp", "Data requirements"), lb(f"NINA × {b}: cung cấp trước buổi workshop", f"NINA × {b}: required before the workshop"),
               lb("NINA ký NDA trước khi nhận số liệu", "NINA signs an NDA before receiving any data"))
    heads(ws, r, [("B", ("#", "#")), ("C", ("Dữ liệu", "Data")), ("D", ("Mục đích sử dụng", "Purpose")),
                  ("E", ("Đầu mối", "Owner")), ("F", ("Hạn", "Due")), ("G", ("Trạng thái", "Status"))])
    r += 1
    dv, first = status_dv(ws)
    for i, it in enumerate(S["data_checklist"], 1):
        cell(ws, f"B{r}", f"{i:02d}", 10, True, RED)
        cell(ws, f"C{r}", bi(it["item"]), fill=BLUSH if it.get("core") else None, border=BOT)
        cell(ws, f"D{r}", bi(it.get("use", "")), 9, color=SUB, border=BOT)
        cell(ws, f"E{r}", T(it.get("owner", "")), 9, border=BOX); cell(ws, f"F{r}", T(it.get("due", "")), 9, border=BOX)
        cell(ws, f"G{r}", first, 9, color=SUB, border=BOX); dv.add(f"G{r}")
        ws.row_dimensions[r].height = est_h([(plain(it["item"]), 44), (plain(it.get("use", "")), 42)]); r += 1
    r += 1
    ws.merge_cells(f"B{r}:G{r}")
    cell(ws, f"B{r}", lb("Dòng hồng: 5 số liệu nền NINA cần trước khi đề xuất mục tiêu.", "Pink rows: the five baseline figures NINA requires before proposing targets."),
         9, color=SUB, italic=True)
    ws.row_dimensions[r].height = 24
    footer(ws, r + 2, b)

def build(spec_path, out):
    global F, LANG
    S = json.load(open(spec_path, encoding="utf-8"))
    LANG = S["brand"].get("lang", "vi")
    if LANG not in ("vi", "en", "bi"): LANG = "vi"
    F = ensure_fonts()
    tmp = os.path.join(os.path.dirname(os.path.abspath(out)), "_brief_img"); os.makedirs(tmp, exist_ok=True)
    b = S["brand"]["name"]
    default_pillars = [
        {"name": lb("PEAK · Đỉnh mùa sale", "PEAK · Sale peaks"), "role": lb("Megalive, campaign lớn", "Megalive, major campaigns"), "share": "~30%"},
        {"name": lb("PROOF · Niềm tin", "PROOF · Trust"), "role": lb("Creator chuyên gia, cộng đồng riêng, review", "Expert creators, own community, reviews"), "share": "~20%"},
        {"name": lb("BASE · Nền doanh số", "BASE · Revenue base"), "role": lb("Livestream hằng ngày, gian hàng, affiliate", "Daily livestream, store ops, affiliate"), "share": "~40%"},
        {"name": lb("SPEED-UP · Tăng tốc", "SPEED-UP · Acceleration"), "role": "KOC mass, flash deal", "share": "~10%"},
        {"name": "HALO · O2O Ecom Center", "role": lb("Ra mắt, Creator Day, sự kiện", "Launches, Creator Day, events"), "share": ""}]
    imgs = {
        "banner": img_banner(f"{tmp}/banner.png", "Discovery brief", f"NINA × {b}",
                             T(S["meta"].get("tagline", "")) or lb("Xác định vấn đề gốc trước khi lập kế hoạch", "Identify the root cause before planning")),
        "tree": img_tree(f"{tmp}/tree.png", S["snapshot"].get("focus_nodes", [])),
        "pillars": img_pillars(f"{tmp}/pillars.png", S["snapshot"].get("pillars") or default_pillars),
        "timeline": img_timeline(f"{tmp}/timeline.png", S["roadmap_img"]),
        "pyramid": img_pyramid(f"{tmp}/pyramid.png", S),
    }
    wb = openpyxl.Workbook()
    tab_guide(wb, S, imgs); tab_snapshot(wb, S, imgs); tab_brief(wb, S); tab_kpi(wb, S)
    tab_scope(wb, S, imgs); tab_roadmap(wb, S, imgs); tab_data(wb, S)
    for ws in wb.worksheets:
        ws.sheet_view.zoomScale = 90
        ws.page_setup.orientation = "landscape"; ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
        ws.print_options.horizontalCentered = True
    wb.save(out)
    print(f"saved {out} · lang={LANG} · {os.path.getsize(out)/1024:.0f} KB")

if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
