"""
02_gerar_memes.py
Pipeline reutilizável de edição, composição tipográfica, controle de qualidade,
exportação multi-formato para Instagram, geração de arquivos editáveis (SVG)
e consolidação de metadados para o projeto Reis das Joias.

REGRA PERMANENTE:
Utiliza exclusivamente templates originais reais de 01_Templates_Originais/.
Nenhuma imagem é gerada ou recriada por inteligência artificial.
"""

import csv
import html
import json
import math
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent
WM_DIR = BASE_DIR / "00_Marca_Dagua"
TPL_DIR = BASE_DIR / "01_Templates_Originais"
EDITED_DIR = BASE_DIR / "02_Memes_Editados"
SQ_DIR = BASE_DIR / "03_Feed_Quadrado"
VERT_DIR = BASE_DIR / "04_Feed_Vertical"
STORY_DIR = BASE_DIR / "05_Stories"
CAP_DIR = BASE_DIR / "06_Legendas"
PENDING_DIR = BASE_DIR / "07_Pendentes_de_Direitos"
EDITABLE_DIR = BASE_DIR / "08_Arquivos_Editaveis"
SCRATCH_DIR = BASE_DIR / "_inspecao"

SPEC_PATH = EDITABLE_DIR / "memes_spec.json"
MANIFEST_PATH = TPL_DIR / "templates_manifest.json"

HANDLE = "@reisdasjoiasoficial"

FONTS = {
    "impact": r"C:\Windows\Fonts\impact.ttf",
    "arial_bold": r"C:\Windows\Fonts\arialbd.ttf",
    "arial_black": r"C:\Windows\Fonts\ariblk.ttf",
    "segoe_bold": r"C:\Windows\Fonts\segoeuib.ttf",
    "segoe": r"C:\Windows\Fonts\segoeui.ttf",
}

SVG_FONT_FAMILY = {
    "impact": "Impact, Arial Black, sans-serif",
    "arial_bold": "Arial, Helvetica, sans-serif",
    "arial_black": "Arial Black, Arial, sans-serif",
    "segoe_bold": "Segoe UI, Arial, sans-serif",
    "segoe": "Segoe UI, Arial, sans-serif",
}

RIGHTS_LABELS = {
    "pendente_revisao": "Pendente de revisão de direitos (uso editorial/referência)",
    "cc_pendente_imagem": "Foto CC BY (Wikimedia) — Pendente de revisão de direito de imagem",
    "uso_comunitario_atencao": "Meme comunitário sem titular formal — Revisão recomendada",
    "liberado": "Liberado para uso comercial",
}


def load_font(font_key: str, size: int) -> ImageFont.FreeTypeFont:
    path = FONTS.get(font_key, FONTS["segoe_bold"])
    return ImageFont.truetype(path, max(10, int(size)))


def analyze_image_quality(path: Path) -> dict:
    """Verifica integridade, resolução e nitidez (variância do Laplaciano via OpenCV)."""
    data = np.fromfile(str(path), dtype=np.uint8)
    img_cv = cv2.imdecode(data, cv2.IMREAD_COLOR)
    if img_cv is None:
        raise ValueError(f"Falha ao ler imagem com OpenCV: {path}")
    h, w = img_cv.shape[:2]
    gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
    sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    return {
        "original_width": int(w),
        "original_height": int(h),
        "sharpness_laplacian": round(sharpness, 1),
        "quality_ok": w >= 350 and h >= 250,
    }


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_w: int, stroke_w: int = 0) -> list[str]:
    """Quebra texto por palavras preservando quebras explícitas (\n) sem cortar palavras."""
    lines = []
    for paragraph in text.split("\n"):
        if paragraph.strip() == "":
            lines.append("")
            continue
        words = paragraph.split(" ")
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip() if cur else w
            bbox = draw.textbbox((0, 0), cand, font=font, stroke_width=stroke_w)
            tw = bbox[2] - bbox[0]
            if tw <= max_w or not cur:
                cur = cand
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def measure_lines(draw: ImageDraw.ImageDraw, lines: list[str], font: ImageFont.FreeTypeFont, stroke_w: int, line_spacing: float = 1.22):
    ascent, descent = font.getmetrics()
    base_line_h = int((ascent + descent) * line_spacing)
    max_w = 0
    for ln in lines:
        if not ln:
            continue
        bb = draw.textbbox((0, 0), ln, font=font, stroke_width=stroke_w)
        max_w = max(max_w, bb[2] - bb[0])
    total_h = base_line_h * len(lines) - int((ascent + descent) * (line_spacing - 1.0))
    return max_w, total_h, base_line_h


def fit_text_in_box(draw: ImageDraw.ImageDraw, text: str, font_key: str, box_w: int, box_h: int,
                    max_size: int, min_size: int, stroke_w: int = 0, line_spacing: float = 1.20):
    """Encontra o maior tamanho de fonte que encaixa confortavelmente no retângulo alvo."""
    target_w = int(box_w * 0.94)
    target_h = int(box_h * 0.92)
    best = None
    for sz in range(max_size, min_size - 1, -2):
        font = load_font(font_key, sz)
        sw = max(0, int(round(stroke_w * (sz / max(max_size, 1))))) if stroke_w > 0 else 0
        if stroke_w > 0:
            sw = max(2, min(stroke_w, int(round(sz * 0.11))))
        lines = wrap_text(draw, text, font, target_w, sw)
        mw, th, lh = measure_lines(draw, lines, font, sw, line_spacing)
        if mw <= target_w and th <= target_h:
            return font, sz, sw, lines, lh, th
        best = (font, sz, sw, lines, lh, th)
    return best


def draw_text_layer(canvas: Image.Image, layer: dict, base_x: int, base_y: int, base_w: int, base_h: int, svg_layers: list):
    """Desenha uma camada de texto (normal ou rotacionada) sobre o canvas RGBA."""
    bx0, by0, bx1, by1 = layer["box"]
    x0 = base_x + int(bx0 * base_w)
    y0 = base_y + int(by0 * base_h)
    x1 = base_x + int(bx1 * base_w)
    y1 = base_y + int(by1 * base_h)
    bw = max(20, x1 - x0)
    bh = max(20, y1 - y0)

    font_key = layer.get("font", "segoe_bold")
    color = layer.get("color", "#111111")
    stroke_color = layer.get("stroke_color")
    stroke_w_req = layer.get("stroke_width", 0) if stroke_color else 0
    align = layer.get("align", "center")
    angle = layer.get("angle", 0)
    max_sz = int(layer.get("max_size", 44) * (base_w / 1080.0))
    min_sz = int(layer.get("min_size", 18) * (base_w / 1080.0))

    temp_draw = ImageDraw.Draw(canvas)
    font, sz, sw, lines, lh, th = fit_text_in_box(
        temp_draw, layer["text"], font_key, bw, bh, max_sz, min_sz, stroke_w_req
    )

    cx = x0 + bw // 2
    cy = y0 + bh // 2

    if angle == 0:
        draw = ImageDraw.Draw(canvas)
        cur_y = y0 + max(0, (bh - th) // 2)
        for ln in lines:
            if ln:
                bb = draw.textbbox((0, 0), ln, font=font, stroke_width=sw)
                lw = bb[2] - bb[0]
                if align == "left":
                    tx = x0 + int(bw * 0.02)
                elif align == "right":
                    tx = x1 - lw - int(bw * 0.02)
                else:
                    tx = x0 + (bw - lw) // 2
                draw.text(
                    (tx, cur_y),
                    ln,
                    font=font,
                    fill=color,
                    stroke_width=sw,
                    stroke_fill=stroke_color if sw > 0 else None,
                )
            cur_y += lh
    else:
        # Render to padded transparent layer, rotate, and paste centered
        pad = int(max(bw, bh) * 0.6)
        tw_c = bw + pad * 2
        th_c = bh + pad * 2
        overlay = Image.new("RGBA", (tw_c, th_c), (0, 0, 0, 0))
        odraw = ImageDraw.Draw(overlay)
        cur_y = pad + max(0, (bh - th) // 2)
        for ln in lines:
            if ln:
                bb = odraw.textbbox((0, 0), ln, font=font, stroke_width=sw)
                lw = bb[2] - bb[0]
                tx = pad + (bw - lw) // 2
                odraw.text(
                    (tx, cur_y),
                    ln,
                    font=font,
                    fill=color,
                    stroke_width=sw,
                    stroke_fill=stroke_color if sw > 0 else None,
                )
            cur_y += lh
        rotated = overlay.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        rx = cx - rotated.width // 2
        ry = cy - rotated.height // 2
        canvas.alpha_composite(rotated, (rx, ry))

    # Record editable SVG layer metadata
    svg_layers.append({
        "lines": lines,
        "x": x0 + int(bw * 0.02) if align == "left" else cx,
        "y_start": y0 + max(0, (bh - th) // 2) + int(sz * 0.85),
        "line_h": lh,
        "font_key": font_key,
        "font_size": sz,
        "color": color,
        "stroke_color": stroke_color if sw > 0 else None,
        "stroke_width": sw,
        "align": align,
        "angle": angle,
        "cx": cx,
        "cy": cy,
    })


def draw_handle(canvas: Image.Image, pos: str, header_h: int, svg_layers: list, wm_style: str = "monocromatico"):
    """Insere discretamente a marca d'água oficial (logo Reis das Joias + @reisdasjoiasoficial) sem interferir na piada."""
    w, h = canvas.size
    is_light_bg = pos in ("top_right_header", "top_right_light", "top_left_light", "bottom_right_light", "bottom_left_light")

    if wm_style == "dourado":
        badge_name = "08_selo_meme_dourado_fundo_claro.png" if is_light_bg else "07_selo_meme_dourado_fundo_escuro.png"
    else:
        badge_name = "06_selo_meme_escuro.png" if is_light_bg else "05_selo_meme_claro.png"

    badge_path = WM_DIR / badge_name
    if badge_path.exists():
        badge = Image.open(badge_path).convert("RGBA")
        # Scale subtly to keep exact discrete proportion (~34-36px height on 1080px canvas)
        target_h = 34 if is_light_bg else 36
        scale = target_h / badge.height
        bw = max(1, int(round(badge.width * scale)))
        bh = target_h
        badge = badge.resize((bw, bh), Image.Resampling.LANCZOS)

        margin = 14
        if pos == "top_right_header":
            tx, ty = w - bw - 26, 12
        elif pos == "top_right_light" or pos == "top_right_dark":
            tx, ty = w - bw - margin, margin
        elif pos == "top_left_light" or pos == "top_left_dark":
            tx, ty = margin, margin
        elif pos == "bottom_left_light" or pos == "bottom_left_dark":
            tx, ty = margin, h - bh - margin
        else:  # bottom_right_light / bottom_right_dark
            tx, ty = w - bw - margin, h - bh - margin

        canvas.alpha_composite(badge, (max(0, tx), max(0, ty)))
        svg_layers.append({
            "type": "image",
            "href": f"../00_Marca_Dagua/{badge_name}",
            "x": max(0, tx),
            "y": max(0, ty),
            "w": bw,
            "h": bh,
        })
        return

    # Fallback texto caso o kit de marca d'água ainda não tenha sido gerado
    draw = ImageDraw.Draw(canvas)
    sz = 20
    font = load_font("segoe_bold", sz)
    bb = draw.textbbox((0, 0), HANDLE, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    margin = 16
    tx = w - tw - margin
    ty = h - th - margin
    draw.text((tx, ty), HANDLE, font=font, fill=(255, 255, 255, 200), stroke_width=2, stroke_fill=(0, 0, 0, 210))


def write_editable_svg(svg_path: Path, canvas_w: int, canvas_h: int, rel_img_path: str,
                       img_x: int, img_y: int, img_w: int, img_h: int,
                       header_h: int, svg_layers: list):
    """Cria arquivo SVG editável em camadas (compatível com Figma, Illustrator, Inkscape e Photopea)."""
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{canvas_w}" height="{canvas_h}" viewBox="0 0 {canvas_w} {canvas_h}">',
        f'  <rect width="{canvas_w}" height="{canvas_h}" fill="#FFFFFF"/>',
        f'  <g id="Template_Original">',
        f'    <image href="{html.escape(rel_img_path)}" x="{img_x}" y="{img_y}" width="{img_w}" height="{img_h}" preserveAspectRatio="none"/>',
        f'  </g>',
    ]
    if header_h > 0:
        parts.append('  <g id="Cabecalho_Branco">')
        parts.append(f'    <rect x="0" y="0" width="{canvas_w}" height="{header_h}" fill="#FFFFFF"/>')
        parts.append('  </g>')

    text_layers = [sl for sl in svg_layers if sl.get("type") != "image"]
    img_layers = [sl for sl in svg_layers if sl.get("type") == "image"]

    parts.append('  <g id="Textos_Editaveis">')
    for idx, sl in enumerate(text_layers, 1):
        anchor = "start" if sl["align"] == "left" else ("end" if sl["align"] == "right" else "middle")
        fam = SVG_FONT_FAMILY.get(sl["font_key"], "Segoe UI, Arial, sans-serif")
        weight = "700" if sl["font_key"] in ("arial_bold", "segoe_bold") else ("900" if sl["font_key"] == "arial_black" else "400")
        transform = f' transform="rotate({-sl["angle"]} {sl["cx"]} {sl["cy"]})"' if sl["angle"] else ""
        stroke_attr = ""
        if sl.get("stroke_color") and sl.get("stroke_width", 0) > 0:
            stroke_attr = f' stroke="{sl["stroke_color"]}" stroke-width="{sl["stroke_width"] * 2}" paint-order="stroke fill" stroke-linejoin="round"'
        op_attr = f' opacity="{sl["opacity"]}"' if "opacity" in sl else ""
        parts.append(
            f'    <text id="texto_{idx}" x="{sl["x"]}" y="{sl["y_start"]}" text-anchor="{anchor}" '
            f'font-family="{fam}" font-size="{sl["font_size"]}" font-weight="{weight}" '
            f'fill="{sl["color"]}"{stroke_attr}{op_attr}{transform}>'
        )
        for li, ln in enumerate(sl["lines"]):
            dy = 0 if li == 0 else sl["line_h"]
            parts.append(f'      <tspan x="{sl["x"]}" dy="{dy}">{html.escape(ln)}</tspan>')
        parts.append('    </text>')
    parts.append('  </g>')

    if img_layers:
        parts.append('  <g id="Marca_Dagua_Oficial">')
        for idx, il in enumerate(img_layers, 1):
            parts.append(
                f'    <image id="marca_dagua_{idx}" href="{html.escape(il["href"])}" '
                f'x="{il["x"]}" y="{il["y"]}" width="{il["w"]}" height="{il["h"]}"/>'
            )
        parts.append('  </g>')

    parts.append('</svg>')
    svg_path.write_text("\n".join(parts), encoding="utf-8")


def export_instagram_format(img_rgb: Image.Image, target_w: int, target_h: int, matte_bg: str,
                            pad_top: int = 0, pad_bottom: int = 0, pad_side: int = 0) -> Image.Image:
    """Encaixa o meme finalizado no formato Instagram sem distorcer, sem cortar e sem IA."""
    canvas = Image.new("RGB", (target_w, target_h), matte_bg)
    avail_w = target_w - pad_side * 2
    avail_h = target_h - pad_top - pad_bottom
    scale = min(avail_w / img_rgb.width, avail_h / img_rgb.height)
    new_w = max(1, int(round(img_rgb.width * scale)))
    new_h = max(1, int(round(img_rgb.height * scale)))
    resized = img_rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    x = pad_side + (avail_w - new_w) // 2
    y = pad_top + (avail_h - new_h) // 2
    canvas.paste(resized, (x, y))
    return canvas


def build_meme(spec: dict, tpl_meta: dict, wm_style: str = "monocromatico") -> dict:
    tpl_path = TPL_DIR / tpl_meta["filename"]
    qinfo = analyze_image_quality(tpl_path)

    orig = Image.open(tpl_path).convert("RGBA")
    ow, oh = orig.size

    # Normalize working image width to 1080px while strictly preserving original aspect ratio
    work_w = 1080
    work_h = int(round(oh * (work_w / ow)))
    base_img = orig.resize((work_w, work_h), Image.Resampling.LANCZOS)

    header_h = 0
    svg_layers = []

    if spec.get("top_header"):
        # Compute clean white Twitter/X style header above the original meme
        tmp = Image.new("RGBA", (work_w, 400), (255, 255, 255, 255))
        tdraw = ImageDraw.Draw(tmp)
        h_font_sz = 42
        h_font = load_font("segoe_bold", h_font_sz)
        pad_x = 46
        lines = wrap_text(tdraw, spec["top_header"], h_font, work_w - pad_x * 2)
        if len(lines) > 4:
            h_font_sz = 36
            h_font = load_font("segoe_bold", h_font_sz)
            lines = wrap_text(tdraw, spec["top_header"], h_font, work_w - pad_x * 2)
        _, text_h, lh = measure_lines(tdraw, lines, h_font, 0, 1.24)
        top_pad = 58  # leaves subtle clean space for official watermark badge at top right
        bot_pad = 32
        header_h = top_pad + text_h + bot_pad

        canvas = Image.new("RGBA", (work_w, header_h + work_h), (255, 255, 255, 255))
        canvas.alpha_composite(base_img, (0, header_h))

        draw = ImageDraw.Draw(canvas)
        cur_y = top_pad
        for ln in lines:
            if ln:
                draw.text((pad_x, cur_y), ln, font=h_font, fill="#111111")
            cur_y += lh

        svg_layers.append({
            "lines": lines,
            "x": pad_x,
            "y_start": top_pad + int(h_font_sz * 0.85),
            "line_h": lh,
            "font_key": "segoe_bold",
            "font_size": h_font_sz,
            "color": "#111111",
            "stroke_color": None,
            "stroke_width": 0,
            "align": "left",
            "angle": 0,
            "cx": pad_x,
            "cy": top_pad,
        })
    else:
        canvas = Image.new("RGBA", (work_w, work_h), (255, 255, 255, 255))
        canvas.alpha_composite(base_img, (0, 0))

    # Draw all overlay/panel text layers on top of the original image region
    for layer in spec.get("layers", []):
        draw_text_layer(canvas, layer, 0, header_h, work_w, work_h, svg_layers)

    # Subtle official watermark badge (logo + @reisdasjoiasoficial)
    draw_handle(canvas, spec.get("handle_pos", "bottom_right_dark"), header_h, svg_layers, wm_style=wm_style)

    final_rgb = canvas.convert("RGB")
    fname = f"{spec['id']}_{spec['slug']}.png"

    # 1. Native edited meme in category folder
    cat_dir = EDITED_DIR / spec["category"]
    cat_dir.mkdir(parents=True, exist_ok=True)
    edited_path = cat_dir / fname
    final_rgb.save(edited_path, "PNG", optimize=True)

    # 2. Instagram formats (Feed Quadrado, Feed Vertical, Stories)
    matte = spec.get("matte_bg", "#FFFFFF")
    sq_img = export_instagram_format(final_rgb, 1080, 1080, matte)
    sq_path = SQ_DIR / fname
    sq_img.save(sq_path, "PNG", optimize=True)

    vert_img = export_instagram_format(final_rgb, 1080, 1350, matte)
    vert_path = VERT_DIR / fname
    vert_img.save(vert_path, "PNG", optimize=True)

    story_img = export_instagram_format(final_rgb, 1080, 1920, matte, pad_top=250, pad_bottom=250, pad_side=30)
    story_path = STORY_DIR / fname
    story_img.save(story_path, "PNG", optimize=True)

    # 3. Editable layered SVG
    svg_name = f"{spec['id']}_{spec['slug']}.svg"
    svg_path = EDITABLE_DIR / svg_name
    write_editable_svg(
        svg_path,
        canvas.width,
        canvas.height,
        f"../01_Templates_Originais/{tpl_meta['filename']}",
        0,
        header_h,
        work_w,
        work_h,
        header_h,
        svg_layers,
    )

    # 4. Individual caption file
    cap_name = f"{spec['id']}_{spec['slug']}.txt"
    cap_path = CAP_DIR / cap_name
    cap_content = (
        f"MEME #{spec['id']} — {tpl_meta['name']}\n"
        f"Categoria: {spec['category_label']}\n"
        f"Formato recomendado: {spec['preferred_format']}\n"
        f"Status de direitos: {RIGHTS_LABELS.get(tpl_meta['rights_status'], tpl_meta['rights_status'])}\n"
        f"{'-'*60}\n\n"
        f"{spec['caption']}\n"
    )
    cap_path.write_text(cap_content, encoding="utf-8")

    # 5. Copy to 07_Pendentes_de_Direitos if pending review
    pending_rel = None
    if tpl_meta["rights_status"] != "liberado":
        p_path = PENDING_DIR / fname
        shutil.copy2(edited_path, p_path)
        pending_rel = f"07_Pendentes_de_Direitos/{fname}"

    # Extract readable meme text summary for search in HTML gallery
    text_pieces = []
    if spec.get("top_header"):
        text_pieces.append(spec["top_header"])
    for ly in spec.get("layers", []):
        text_pieces.append(ly["text"])
    meme_text_full = " | ".join(text_pieces)

    return {
        "id": spec["id"],
        "slug": spec["slug"],
        "filename": fname,
        "category": spec["category"],
        "category_label": spec["category_label"],
        "template_name": tpl_meta["name"],
        "template_key": tpl_meta["key"],
        "style": spec["style"],
        "preferred_format": spec["preferred_format"],
        "dimensions": {
            "edited": f"{final_rgb.width}x{final_rgb.height}",
            "feed_quadrado": "1080x1080",
            "feed_vertical": "1080x1350",
            "stories": "1080x1920",
        },
        "paths": {
            "template_original": f"01_Templates_Originais/{tpl_meta['filename']}",
            "edited": f"02_Memes_Editados/{spec['category']}/{fname}",
            "feed_quadrado": f"03_Feed_Quadrado/{fname}",
            "feed_vertical": f"04_Feed_Vertical/{fname}",
            "stories": f"05_Stories/{fname}",
            "legenda": f"06_Legendas/{cap_name}",
            "pendente_direitos": pending_rel,
            "editavel_svg": f"08_Arquivos_Editaveis/{svg_name}",
        },
        "meme_text": meme_text_full,
        "caption": spec["caption"],
        "source": {
            "image_url": tpl_meta["url"],
            "source_page": tpl_meta["source_page"],
            "origin": tpl_meta["origin"],
        },
        "rights": {
            "status": tpl_meta["rights_status"],
            "label": RIGHTS_LABELS.get(tpl_meta["rights_status"], tpl_meta["rights_status"]),
            "note": tpl_meta["rights_note"],
        },
        "quality_check": qinfo,
        "scores": spec["scores"],
    }


def generate_inspection_sheets(records: list[dict]):
    """Gera 5 folhas de inspeção visual em alta resolução (10 memes por folha, 2x5)."""
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    font = load_font("arial_bold", 20)
    for chunk_idx in range(0, len(records), 10):
        chunk = records[chunk_idx:chunk_idx + 10]
        cols, rows = 2, 5
        cell_w, cell_h = 760, 580
        sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (26, 26, 30))
        draw = ImageDraw.Draw(sheet)
        for i, rec in enumerate(chunk):
            r, c = divmod(i, cols)
            x0, y0 = c * cell_w, r * cell_h
            im = Image.open(BASE_DIR / rec["paths"]["edited"]).convert("RGB")
            im.thumbnail((cell_w - 24, cell_h - 54), Image.Resampling.LANCZOS)
            ix = x0 + (cell_w - im.width) // 2
            iy = y0 + 42 + ((cell_h - 50) - im.height) // 2
            sheet.paste(im, (ix, iy))
            draw.rectangle([x0 + 2, y0 + 2, x0 + cell_w - 3, y0 + 36], fill=(42, 42, 50))
            title = f"#{rec['id']} [{rec['category']}] {rec['template_name']} ({rec['dimensions']['edited']})"
            draw.text((x0 + 10, y0 + 8), title[:72], fill=(255, 255, 255), font=font)
            draw.rectangle([x0 + 1, y0 + 1, x0 + cell_w - 2, y0 + cell_h - 2], outline=(75, 75, 86))
        start_id = chunk[0]["id"]
        end_id = chunk[-1]["id"]
        out_p = SCRATCH_DIR / f"inspect_{start_id}_{end_id}.jpg"
        sheet.save(out_p, quality=88)
        print(f"[INSPEÇÃO] Folha salva: {out_p}")


def write_consolidated_captions(records: list[dict]):
    md_lines = ["# Legendas para Instagram — Acervo de 50 Memes Reis das Joias\n"]
    for rec in records:
        md_lines.append(f"## #{rec['id']} — {rec['template_name']} (`{rec['category']}`)")
        md_lines.append(f"- **Arquivo:** `{rec['filename']}`")
        md_lines.append(f"- **Formato recomendado:** {rec['preferred_format']}")
        md_lines.append(f"- **Nota editorial estimada:** {rec['scores']['media_ponderada']}/10")
        md_lines.append("")
        md_lines.append("```text")
        md_lines.append(rec["caption"])
        md_lines.append("```")
        md_lines.append("")
    (CAP_DIR / "todas_legendas.md").write_text("\n".join(md_lines), encoding="utf-8")

    with open(CAP_DIR / "todas_legendas.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ID", "Arquivo", "Categoria", "Template", "Formato_Recomendado", "Nota_Editorial", "Status_Direitos", "Legenda"])
        for rec in records:
            w.writerow([
                rec["id"], rec["filename"], rec["category_label"], rec["template_name"],
                rec["preferred_format"], rec["scores"]["media_ponderada"], rec["rights"]["label"],
                rec["caption"].replace("\n", " | ")
            ])


def write_pending_report(records: list[dict]):
    pending = [r for r in records if r["rights"]["status"] != "liberado"]
    lines = [
        "# Memes Pendentes de Revisão de Direitos de Utilização\n",
        f"Total de arquivos nesta fila de revisão: **{len(pending)} de {len(records)}**.\n",
        "> **Nota jurídica e editorial:** A disponibilidade pública de um template de meme na internet não constitui autorização automática para uso comercial/publicitário. Conforme a regra permanente do projeto, nenhuma imagem original foi recriada com IA; todos os templates originais foram preservados e devidamente sinalizados para revisão antes de impulsionamento pago ou uso comercial.\n",
        "| ID | Arquivo | Template | Status | Origem / Observação |",
        "|---|---|---|---|---|",
    ]
    for r in pending:
        lines.append(f"| #{r['id']} | `{r['filename']}` | {r['template_name']} | {r['rights']['label']} | {r['rights']['note']} |")
    (PENDING_DIR / "RELATORIO_PENDENTES.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    import sys
    wm_style = "dourado" if "--dourado" in sys.argv else "monocromatico"
    only_from = None
    if "--de" in sys.argv:
        idx = sys.argv.index("--de")
        if idx + 1 < len(sys.argv):
            only_from = sys.argv[idx + 1].zfill(3)

    for d in (EDITED_DIR, SQ_DIR, VERT_DIR, STORY_DIR, CAP_DIR, PENDING_DIR, EDITABLE_DIR):
        d.mkdir(parents=True, exist_ok=True)

    specs = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    tpl_by_id = {m["id"]: m for m in manifest}

    existing_by_id = {}
    memes_json_path = BASE_DIR / "memes.json"
    if only_from and memes_json_path.exists():
        for r in json.loads(memes_json_path.read_text(encoding="utf-8")):
            existing_by_id[r["id"]] = r

    records = []
    rendered_now = []
    for sp in specs:
        if only_from and sp["id"] < only_from and sp["id"] in existing_by_id:
            records.append(existing_by_id[sp["id"]])
            continue
        tpl_meta = tpl_by_id[sp["template_id"]]
        rec = build_meme(sp, tpl_meta, wm_style=wm_style)
        records.append(rec)
        rendered_now.append(rec)
        print(f"[OK] #{rec['id']} {rec['filename']:46s} -> {rec['dimensions']['edited']} | score={rec['scores']['media_ponderada']}")

    # Save root memes.json and memes_data.js (for 100% offline file:// HTML gallery)
    memes_json_path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")

    memes_js_path = BASE_DIR / "memes_data.js"
    memes_js_path.write_text(
        "window.MEMES_DATA = " + json.dumps(records, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )

    write_consolidated_captions(records)
    write_pending_report(records)
    generate_inspection_sheets(rendered_now if only_from else records)
    print(f"\n=== CONCLUÍDO: {len(rendered_now)} renderizados agora | Total no acervo: {len(records)} memes! ===")


if __name__ == "__main__":
    main()
