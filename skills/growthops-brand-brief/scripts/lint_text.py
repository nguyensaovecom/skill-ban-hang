#!/usr/bin/env python3
"""Soát văn phong cho spec Brief (.json) hoặc prompt deck (.md).
Usage: python3 lint_text.py FILE [vi|en]
Báo: dịch trong ngoặc, cụm từ kiểu AI, khẩu ngữ (văn nói, không phải văn business), gạch dài nối ý, câu quá dài, chữ Việt lọt vào bản tiếng Anh.
"""
import sys, re, json

BAN_VI = ["toàn diện", "tối ưu hóa", "đột phá", "nâng tầm", "khai phá", "tiềm năng to lớn", "hành trình", "trong bối cảnh",
          "không chỉ", "đóng vai trò", "mang lại giá trị", "góp phần", "mạnh mẽ", "một cách hiệu quả", "chìa khóa",
          "hãy cùng", "với kinh nghiệm", "đảm bảo", "vượt trội", "hàng đầu thị trường", "giải pháp tối ưu", "đa dạng hóa",
          "thúc đẩy", "tạo nên sự khác biệt", "đồng hành", "trọn vẹn", "bền vững và"]
BAN_EN = ["leverage", "seamless", "holistic", "unlock", "empower", "robust", "cutting-edge", "synergy", "landscape",
          "not only", "journey", "elevate", "delve", "game-changer", "best-in-class", "world-class", "state-of-the-art",
          "drive growth", "at the end of the day", "in today's"]
# Văn nói, tiếng lóng, xưng hô thân mật: không hợp văn bản business
CASUAL_VI = [r"\bra số\b(?! liệu)", r"\bđẩy số\b", r"\bkéo số\b", r"\bchạy số\b", r"\bngon\b", r"\bkhủng\b", r"\bxịn\b",
             r"\bổn áp\b", r"\bnhé\b", r"\bnha\b", r"\bạ\b", r"\bokela\b", r"\bok\b", r"\btoang\b", r"\bquá trời\b",
             r"\bnhiều lắm\b", r"\bsiêu (tốt|nhiều|cao|rẻ|đỉnh)\b", r"\bbá đạo\b", r"\bđỉnh của chóp\b", r"\bmấy (cái|bên|KOC|creator|SKU)\b",
             r"\b(chúng|tụi|bọn) mình\b", r"\banh/chị\b", r"\bbạn ơi\b", r"\blo (phần|hàng|bán|việc|khâu)\b",
             r"\bbán (ầm ầm|đắt như tôm tươi|sập sàn)\b", r"\bcháy hàng\b", r"\bgiành công\b", r"\bchỗ (trống|nghẽn)\b"]
CASUAL_EN = [r"\b\w+(n't|'ll|'re|'ve|'m)\b", r"\b(it|that|there|here|what|let|who)'s\b", r"\b(gonna|wanna|gotta|kinda|sorta)\b",
             r"\b(awesome|cool|stuff|guys|hey|okay|ok)\b", r"\b(a lot of|lots of|tons of|pretty much|big time|no-brainer)\b",
             r"\bsuper (good|easy|fast|cheap)\b", r"\bhuge\b"]
VI_CHARS = re.compile(r"[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)
PAREN_EN = re.compile(r"(\S+)\s*\(([A-Za-z][A-Za-z0-9 &/\-\.]{2,40})\)")
SKIP_KEYS = {"id", "layer", "tier", "code", "primary", "secondary", "contact", "lang"}

def texts_from(path, lang):
    if path.endswith(".json"):
        S = json.load(open(path, encoding="utf-8")); out = []
        def walk(x, k=""):
            if isinstance(x, dict):
                for kk, v in x.items():
                    if kk in SKIP_KEYS: continue
                    if kk in ("vi", "en") and lang in ("vi", "en") and kk != lang: continue
                    walk(v, kk)
            elif isinstance(x, list):
                for v in x: walk(v, k)
            elif isinstance(x, str) and x.strip():
                out.append(x)
        walk(S); return out
    lines, code = [], False
    for ln in open(path, encoding="utf-8"):
        if ln.strip().startswith("`" * 3): code = not code; continue
        if not code and ln.strip() and not ln.lstrip().startswith(("|---", "#")): lines.append(ln.strip())
    return lines

def main():
    path = sys.argv[1]; lang = sys.argv[2] if len(sys.argv) > 2 else "vi"
    issues = []
    for t in texts_from(path, lang):
        low = t.lower()
        for b in (BAN_VI if lang == "vi" else BAN_EN):
            if b in low: issues.append(("Cụm từ kiểu AI", b, t))
        for pat in (CASUAL_VI if lang == "vi" else CASUAL_EN):
            m0 = re.search(pat, t, re.I)
            if m0: issues.append(("Khẩu ngữ", m0.group(0), t))
        if lang == "vi":
            for m in PAREN_EN.finditer(t):
                inner = m.group(2)
                if VI_CHARS.search(m.group(1)) and not re.fullmatch(r"[A-Z]{1,2}\d{1,2}", inner):
                    issues.append(("Ngoặc cần xem lại", m.group(0), t))
        if lang == "en" and VI_CHARS.search(t):
            issues.append(("Chữ Việt trong bản EN", "", t))
        if " — " in t or " – " in t:
            issues.append(("Gạch dài nối ý", "—", t))
        for s in re.split(r"(?<=[\.\!\?;])\s+| · ", t):
            if len(s.split()) > 35: issues.append(("Câu dài > 35 chữ", str(len(s.split())), s))
    seen = set()
    for kind, hit, t in issues:
        key = (kind, t[:80])
        if key in seen: continue
        seen.add(key); print(f"[{kind}] {hit} :: {t[:140]}")
    print(f"\nTổng: {len(seen)} điểm cần sửa" if seen else "Không có lỗi văn phong.")

if __name__ == "__main__":
    main()
