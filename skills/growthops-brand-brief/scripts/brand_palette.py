#!/usr/bin/env python3
"""Map a brand's colours onto the NINA deck token roles. Usage: python3 brand_palette.py "#1F2B3A" ["#F2C14E"]"""
import sys, colorsys

def rgb(h): h = h.lstrip("#"); return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def hx(c): return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02X}" for v in c)
def mix(a, b, t): return [a[i] * (1 - t) + b[i] * t for i in range(3)]
def lum(c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = map(f, c); return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + 0.05) / (lb + 0.05)

def dark_tone(h, l, s, W):
    """Darker tone of the brand hue that carries white text at >= 4.5:1.
    Saturated light colours (coral, yellow) are toned down first so Dark never turns neon."""
    d = colorsys.hls_to_rgb(h, max(0.08, l * 0.72), s)
    if contrast(d, W) >= 4.5:
        return d
    s2, l2 = min(s, 0.65), l * 0.72
    while l2 > 0.08:
        d = colorsys.hls_to_rgb(h, l2, s2)
        if contrast(d, W) >= 4.5:
            return d
        l2 -= 0.01
    return d

def palette(primary, accent=None):
    p = rgb(primary); W = [1, 1, 1]
    h, l, s = colorsys.rgb_to_hls(*p)
    dark = dark_tone(h, l, s, W)
    midc = colorsys.hls_to_rgb(h, min(0.85, l + (1 - l) * 0.30), s)
    out = {
        "Primary (thay Đỏ NINA #E60012)": hx(p),
        "Dark (thay Đỏ đậm #B3151B)": hx(dark),
        "Mid (thay Đỏ trung #EE515D)": hx(midc),
        "Light (thay Hồng nhạt #FBE3E3)": hx(mix(p, W, 0.86)),
        "Blush (thay Hồng rất nhạt #FEF4F5)": hx(mix(p, W, 0.95)),
        "Panel Grey": "#F0F0F0", "Mid Grey": "#A0A0A0", "Secondary text": "#6B6B6B", "Text": "#111111", "White": "#FFFFFF",
    }
    if accent: out["Accent (chỉ để nhấn số lớn/nhãn, tối đa 5% diện tích)"] = accent.upper()
    cw, cd = contrast(p, W), contrast(dark, W)
    if cw >= 4.5: tip = "từ 4.5: chữ trắng dùng được mọi cỡ trên nền Primary"
    elif cw >= 3: tip = "3–4.5: chữ trắng chỉ dùng cỡ từ 24 px đậm; chữ nhỏ đặt trên nền Dark"
    else: tip = "dưới 3: không đặt chữ trắng trên Primary, dùng chữ #111111"
    notes = [f"Tương phản chữ trắng trên Primary = {cw:.1f}:1 ({tip}).",
             f"Tương phản chữ trắng trên Dark = {cd:.1f}:1. Dùng Dark cho nền có chữ trắng: hàng tiêu đề bảng, thẻ kết luận, trang kết."]
    if cw < 4.5:
        notes.append("Nhãn mục và tiêu đề slide: chữ #111111, gạch nhấn Primary bên dưới.")
    if s < 0.15: notes.append("Primary gần trung tính (đen/xám): dùng Accent của brand cho ô số và vòng tròn đầu trang, Primary cho chữ.")
    return out, notes

if __name__ == "__main__":
    o, n = palette(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print("| Vai trò màu | Mã |\n|---|---|")
    for k, v in o.items(): print(f"| {k} | `{v}` |")
    print(); [print("- " + x) for x in n]
