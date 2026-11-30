"""
04_criar_marca_dagua.py
Cria o Kit Oficial de Marca d'Água da Reis das Joias em 00_Marca_Dagua/
a partir da logo oficial fornecida (RGBA transparente), gerando:
  - Logo oficial recortada (alta resolução, fundo transparente)
  - Versão monocromática branca (para fundos escuros e fotos)
  - Versão monocromática escura/grafite (para fundos claros)
  - Versão dourada sutil (opacidade calibrada)
  - Selos horizontais discretos (logo + @reisdasjoiasoficial) para memes
  - Preview visual comparativo (preview_kit_marca_dagua.png)
"""

import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent
WM_DIR = BASE_DIR / "00_Marca_Dagua"
WM_DIR.mkdir(parents=True, exist_ok=True)

UPLOADED_LOGO = WM_DIR / "00_logo_original_enviada.png"
FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
HANDLE = "@reisdasjoiasoficial"


def trim_transparent(im: Image.Image, pad: int = 8) -> Image.Image:
    im = im.convert("RGBA")
    arr = np.array(im)
    alpha = arr[:, :, 3]
    ys, xs = np.where(alpha > 10)
    if len(xs) == 0:
        return im
    x0, x1 = max(0, int(xs.min()) - pad), min(im.width, int(xs.max()) + pad + 1)
    y0, y1 = max(0, int(ys.min()) - pad), min(im.height, int(ys.max()) + pad + 1)
    return im.crop((x0, y0, x1, y1))


def make_monochrome_watermark(logo: Image.Image, tone: str = "white", opacity: float = 0.82) -> Image.Image:
    """
    Converte a logo RGBA para marca d'água monocromática elegante preservando
    sutilmente o relevo/contraste interno da coroa e das letras.
    """
    arr = np.array(logo.convert("RGBA")).astype(np.float32)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    # Luminance normalized 0..1
    lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0

    out = np.zeros_like(arr)
    if tone == "white":
        # Bright crisp white with gentle tonal depth so inner details stay readable
        val = 232.0 + 23.0 * lum
        out[:, :, 0] = val
        out[:, :, 1] = val
        out[:, :, 2] = val
        # Slight boost on darker outlines inside the logo so shape stays crisp
        eff_alpha = a * (0.78 + 0.22 * lum) * opacity
        out[:, :, 3] = np.clip(eff_alpha, 0, 255)
    else:
        # Refined dark charcoal/graphite (never harsh pure black)
        val = 28.0 + 42.0 * (1.0 - lum)
        out[:, :, 0] = val
        out[:, :, 1] = val
        out[:, :, 2] = val + 6.0
        eff_alpha = a * (0.74 + 0.26 * (1.0 - lum)) * opacity
        out[:, :, 3] = np.clip(eff_alpha, 0, 255)

    return Image.fromarray(out.astype(np.uint8), "RGBA")


def make_subtle_color(logo: Image.Image, opacity: float = 0.65) -> Image.Image:
    arr = np.array(logo.convert("RGBA")).astype(np.float32)
    arr[:, :, 3] = np.clip(arr[:, :, 3] * opacity, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def add_soft_shadow(img: Image.Image, offset=(0, 2), radius: float = 4.0, shadow_alpha: float = 0.55) -> Image.Image:
    pad = int(radius * 3) + 6
    w, h = img.size
    canvas = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    alpha = img.split()[3]
    shadow = Image.new("RGBA", img.size, (0, 0, 0, int(255 * shadow_alpha)))
    shadow.putalpha(alpha.point(lambda p: int(p * shadow_alpha)))
    sh_canvas = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sh_canvas.paste(shadow, (pad + offset[0], pad + offset[1]))
    sh_canvas = sh_canvas.filter(ImageFilter.GaussianBlur(radius))
    canvas.alpha_composite(sh_canvas, (0, 0))
    canvas.alpha_composite(img, (pad, pad))
    return canvas


def build_horizontal_badge(logo_icon: Image.Image, tone: str = "dark", icon_h: int = 38, font_size: int = 21) -> Image.Image:
    """
    Cria selo discreto horizontal: [mini-logo oficial] @reisdasjoiasoficial
    Ideal para memes no Instagram (protege autoria sem parecer propaganda).
    """
    scale = icon_h / logo_icon.height
    icon_w = max(1, int(round(logo_icon.width * scale)))
    icon = logo_icon.resize((icon_w, icon_h), Image.Resampling.LANCZOS)

    font = ImageFont.truetype(FONT_BOLD, font_size)
    dummy = Image.new("RGBA", (600, 100), (0, 0, 0, 0))
    ddraw = ImageDraw.Draw(dummy)
    sw = 2 if tone == "light" else 0
    bb = ddraw.textbbox((0, 0), HANDLE, font=font, stroke_width=sw)
    tw = bb[2] - bb[0]
    th = bb[3] - bb[1]

    gap = 9
    pad = 8
    total_w = pad * 2 + icon_w + gap + tw
    total_h = pad * 2 + max(icon_h, th + 4)

    badge = Image.new("RGBA", (total_w, total_h), (0, 0, 0, 0))

    if tone == "light":
        # For dark/photo backgrounds: crisp white icon + soft shadow + white handle with dark outline
        icon_shadow = add_soft_shadow(icon, offset=(0, 1), radius=2.5, shadow_alpha=0.70)
        # Paste centered on icon slot
        ix = pad - (icon_shadow.width - icon_w) // 2
        iy = (total_h - icon_shadow.height) // 2
        badge.alpha_composite(icon_shadow, (max(0, ix), max(0, iy)))
        draw = ImageDraw.Draw(badge)
        ty = (total_h - th) // 2 - bb[1]
        draw.text(
            (pad + icon_w + gap, ty),
            HANDLE,
            font=font,
            fill=(255, 255, 255, 220),
            stroke_width=2,
            stroke_fill=(0, 0, 0, 215),
        )
    else:
        # For white/light backgrounds: clean graphite icon + subtle gray-graphite handle
        iy = (total_h - icon_h) // 2
        badge.alpha_composite(icon, (pad, iy))
        draw = ImageDraw.Draw(badge)
        ty = (total_h - th) // 2 - bb[1]
        draw.text(
            (pad + icon_w + gap, ty),
            HANDLE,
            font=font,
            fill=(82, 86, 98, 215),
        )

    return trim_transparent(badge, pad=4)


def build_preview(logo_crop, wm_white, wm_dark, wm_gold, badge_light, badge_dark):
    W, H = 1280, 820
    canvas = Image.new("RGB", (W, H), (242, 244, 248))
    draw = ImageDraw.Draw(canvas)
    f_title = ImageFont.truetype(FONT_BOLD, 24)
    f_sub = ImageFont.truetype(FONT_BOLD, 16)

    # Top title
    draw.text((32, 22), "Kit Oficial de Marca d'Água — Reis das Joias (@reisdasjoiasoficial)", fill=(20, 24, 34), font=f_title)

    # 4 panels: Top-Left (Logo oficial em branco), Top-Right (Branca em escuro),
    # Bot-Left (Escura em claro), Bot-Right (Selos horizontais para memes)
    boxes = [
        (32, 74, 624, 424, (255, 255, 255), "01. Logo Oficial Transparente + Dourada Sutil (65%)", (30, 34, 44)),
        (656, 74, 1248, 424, (22, 25, 33), "02. Marca d'Água Branca (para fotos escuras / Reels)", (235, 238, 245)),
        (32, 448, 624, 788, (255, 255, 255), "03. Marca d'Água Escura/Grafite (para fundos claros)", (30, 34, 44)),
        (656, 448, 1248, 788, (36, 40, 50), "04. Selos Discretos Aplicados nos 50 Memes", (235, 238, 245)),
    ]
    for x0, y0, x1, y1, bg, title, tc in boxes:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=bg, outline=(210, 214, 222), width=1)
        draw.text((x0 + 18, y0 + 14), title, fill=tc, font=f_sub)

    def paste_fit(im_rgba, cx, cy, max_w, max_h):
        cp = im_rgba.copy()
        cp.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
        canvas.paste(cp, (cx - cp.width // 2, cy - cp.height // 2), cp)

    paste_fit(logo_crop, 200, 265, 220, 220)
    paste_fit(wm_gold, 460, 265, 220, 220)
    paste_fit(wm_white, 952, 265, 270, 250)
    paste_fit(wm_dark, 328, 635, 270, 250)

    # Panel 4: light strip + dark strip showing both horizontal meme badges at 1.5x preview
    draw.rounded_rectangle([684, 510, 1220, 624], radius=10, fill=(255, 255, 255))
    draw.rounded_rectangle([684, 646, 1220, 760], radius=10, fill=(18, 20, 26))
    b_dark_big = badge_dark.resize((int(badge_dark.width * 1.45), int(badge_dark.height * 1.45)), Image.Resampling.LANCZOS)
    b_light_big = badge_light.resize((int(badge_light.width * 1.45), int(badge_light.height * 1.45)), Image.Resampling.LANCZOS)
    canvas.paste(b_dark_big, (952 - b_dark_big.width // 2, 567 - b_dark_big.height // 2), b_dark_big)
    canvas.paste(b_light_big, (952 - b_light_big.width // 2, 703 - b_light_big.height // 2), b_light_big)

    out_p = WM_DIR / "preview_kit_marca_dagua.png"
    canvas.save(out_p, "PNG", optimize=True)
    return out_p


def main():
    # Copy untouched original uploaded logo into 00_Marca_Dagua/ if from external source
    orig_copy = WM_DIR / "00_logo_original_enviada.png"
    if UPLOADED_LOGO.resolve() != orig_copy.resolve():
        shutil.copy2(UPLOADED_LOGO, orig_copy)

    raw = Image.open(orig_copy).convert("RGBA")
    logo_crop = trim_transparent(raw, pad=10)
    logo_crop.save(WM_DIR / "01_logo_oficial_recortada.png", "PNG", optimize=True)

    wm_white = make_monochrome_watermark(logo_crop, tone="white", opacity=0.86)
    wm_white.save(WM_DIR / "02_marca_dagua_branca.png", "PNG", optimize=True)

    wm_dark = make_monochrome_watermark(logo_crop, tone="dark", opacity=0.78)
    wm_dark.save(WM_DIR / "03_marca_dagua_escura.png", "PNG", optimize=True)

    wm_gold = make_subtle_color(logo_crop, opacity=0.68)
    wm_gold.save(WM_DIR / "04_marca_dagua_dourada_sutil.png", "PNG", optimize=True)

    # Compact crisp horizontal badges for memes (uses official logo icon + @reisdasjoiasoficial)
    # Using official subtle color icon on dark & light badges looks super premium AND recognizable!
    # Let's generate BOTH monochrome and official-gold icon badges; default to subtle monochrome for organic meme look,
    # and also save official-gold icon badges so user has full choice!
    badge_light = build_horizontal_badge(wm_white, tone="light", icon_h=34, font_size=20)
    badge_light.save(WM_DIR / "05_selo_meme_claro.png", "PNG", optimize=True)

    badge_dark = build_horizontal_badge(wm_dark, tone="dark", icon_h=34, font_size=20)
    badge_dark.save(WM_DIR / "06_selo_meme_escuro.png", "PNG", optimize=True)

    badge_gold_light = build_horizontal_badge(logo_crop, tone="light", icon_h=36, font_size=20)
    badge_gold_light.save(WM_DIR / "07_selo_meme_dourado_fundo_escuro.png", "PNG", optimize=True)

    badge_gold_dark = build_horizontal_badge(logo_crop, tone="dark", icon_h=36, font_size=20)
    badge_gold_dark.save(WM_DIR / "08_selo_meme_dourado_fundo_claro.png", "PNG", optimize=True)

    prev = build_preview(logo_crop, wm_white, wm_dark, wm_gold, badge_light, badge_dark)
    print(f"Kit completo gerado em {WM_DIR}")
    print(f"Preview salvo em: {prev}")
    print(f"Dimensões -> logo recortada: {logo_crop.size} | selo claro: {badge_light.size} | selo escuro: {badge_dark.size}")


if __name__ == "__main__":
    main()
