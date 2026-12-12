"""Generate and validate the approved TDM Research identity. Requires rsvg-convert."""

import argparse
from pathlib import Path
import shutil
import struct
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
INK = "#111820"
GREEN = "#C2FF48"
WHITE = "#FFFFFF"
FONT = "Bahnschrift,Arial,Helvetica,sans-serif"


def mark(x, y, scale=1, color=INK, accent=GREEN):
    shapes = (
        f'<path d="M38 31H65L96 64M38 90H78M38 149H65L96 116M139 90H174" fill="none" stroke="{color}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="10" y="18" width="27" height="27" rx="4" fill="{color}"/>'
        f'<rect x="10" y="77" width="27" height="27" rx="4" fill="{color}"/>'
        f'<rect x="10" y="136" width="27" height="27" rx="4" fill="{color}"/>'
        f'<path d="M110 51L149 90L110 129L71 90Z" fill="{color}"/>'
        f'<path d="M110 76L124 90L110 104L96 90Z" fill="{accent}"/>'
    )
    return f'<g transform="translate({x} {y}) scale({scale})">{shapes}</g>'


def background(width, height, mode="green", grid=False):
    if mode == "transparent":
        return ""
    if mode == "dark":
        return f'<rect width="{width}" height="{height}" fill="{INK}"/>'
    defs = (
        '<defs><linearGradient id="base" x2="1" y2="1">'
        '<stop stop-color="#E9FFAD"/><stop offset=".52" stop-color="#C2FF48"/>'
        '<stop offset="1" stop-color="#9BE540"/></linearGradient>'
        '<radialGradient id="glow" cx=".78" cy=".1" r=".75">'
        '<stop stop-color="#FFFFFF" stop-opacity=".32"/>'
        '<stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>'
        f'<pattern id="grid" width="44" height="44" patternUnits="userSpaceOnUse">'
        f'<path d="M44 0H0V44" fill="none" stroke="{INK}" stroke-opacity=".055"/></pattern></defs>'
    )
    layers = f'<rect width="{width}" height="{height}" fill="url(#base)"/>'
    layers += f'<rect width="{width}" height="{height}" fill="url(#glow)"/>'
    if grid:
        layers += f'<rect x="{width // 2}" width="{width // 2}" height="{height}" fill="url(#grid)"/>'
    return defs + layers


def svg(width, height, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{body}</svg>\n'


def title(x, y, subtitle_y, size, color=INK, centered=False):
    anchor = ' text-anchor="middle"' if centered else ""
    return (
        f'<g fill="{color}" font-family="{FONT}"{anchor}>'
        f'<text x="{x}" y="{y}" font-size="{size}" font-weight="700">TDM Research</text>'
        f'<text x="{x + (0 if centered else 8)}" y="{subtitle_y}" font-size="{28 if size > 100 else 18}" letter-spacing="4">TYPE-DECISION MODEL RESEARCH</text>'
        '</g>'
    )


def assets():
    files = {}

    def add(path, width, height, body, png_size=None):
        files[path] = (svg(width, height, body), png_size or (width, height))

    banner = background(1600, 400, grid=True)
    banner += f'<text x="68" y="78" fill="{INK}" font-family="{FONT}" font-size="17" letter-spacing="3">TYPE-DECISION MODELS</text>'
    banner += f'<text x="66" y="214" fill="{INK}" font-family="{FONT}" font-size="88" font-weight="700">TDM Research</text>'
    banner += f'<text x="70" y="289" fill="{INK}" font-family="{FONT}" font-size="24" letter-spacing="2.5">UNDERSTANDING STRUCTURED DECISIONS</text>'
    banner += f'<rect x="70" y="344" width="56" height="4" rx="2" fill="{INK}"/>'
    banner += '<circle cx="1280" cy="200" r="255" fill="none" stroke="#FFFFFF" stroke-opacity=".3"/>'
    banner += mark(1118, 38, 1.8)
    add("banner.svg", 1600, 400, banner)
    add("tdm-research-banner.svg", 1600, 400, banner)

    variants = [
        ("", "green", INK, GREEN),
        ("-transparent", "transparent", INK, GREEN),
        ("-dark", "dark", WHITE, GREEN),
        ("-light", "transparent", WHITE, GREEN),
        ("-monochrome", "transparent", "#000000", WHITE),
    ]
    for suffix, mode, color, accent in variants:
        horizontal = background(2000, 400, mode)
        horizontal += mark(94, 43, 1.75, color, accent)
        horizontal += title(490, 225, 313, 132, color)
        add(f"lockup/lockup-horizontal{suffix}.svg", 2000, 400, horizontal)

        if suffix in ("", "-transparent", "-dark"):
            vertical = background(600, 600, mode)
            vertical += mark(138, 72, 1.8, color, accent)
            vertical += title(300, 455, 500, 48, color, True)
            add(f"lockup/lockup-vertical{suffix}.svg", 600, 600, vertical, (1200, 1200))

    for suffix, color, accent in [
        ("", INK, GREEN),
        ("-color", GREEN, WHITE),
        ("-light", WHITE, GREEN),
        ("-white", WHITE, GREEN),
    ]:
        add(f"symbol/symbol{suffix}.svg", 200, 200, mark(10, 10, 1, color, accent), (1024, 1024))

    for suffix, mode, color in [
        ("", "green", INK),
        ("-transparent", "transparent", INK),
        ("-dark", "dark", WHITE),
        ("-light", "transparent", WHITE),
    ]:
        wordmark = background(1200, 300, mode) + title(50, 145, 215, 100, color)
        add(f"wordmark/wordmark{suffix}.svg", 1200, 300, wordmark)

    avatar = background(512, 512) + mark(76, 76, 2)
    add("avatar/profile.svg", 512, 512, avatar)
    favicon = background(200, 200) + mark(10, 10)
    add("favicon/favicon.svg", 200, 200, favicon, (256, 256))
    add("favicon/safari-pinned-tab.svg", 200, 200, mark(10, 10, color="#000000", accent=WHITE), (256, 256))
    for size in (192, 512):
        add(f"social/android-chrome-{size}x{size}.svg", 200, 200, favicon, (size, size))
    add("social/apple-touch-icon.svg", 200, 200, favicon, (180, 180))
    social = background(1200, 630, grid=True)
    social += title(70, 260, 320, 78)
    social += mark(815, 150, 1.75)
    add("social/opengraph.svg", 1200, 630, social)

    master = background(1000, 1000)
    master += mark(50, 45, 1.4) + title(340, 175, 220, 70)
    master += f'<rect y="340" width="1000" height="300" fill="{INK}"/>'
    master += mark(50, 365, 1.4, WHITE, GREEN) + title(340, 495, 540, 70, WHITE)
    master += mark(100, 715, 1.1) + mark(475, 735, .8) + mark(745, 755, .6)
    add("tdm-research-master.svg", 1000, 1000, master, (2000, 2000))
    return files


def png_size(path):
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", path
    return struct.unpack(">II", data[16:24])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = assets()
    for relative, (content, size) in files.items():
        source = ROOT / "svg" / relative
        png = ROOT / "png" / Path(relative).with_suffix(".png")
        ET.fromstring(content)
        if not args.check:
            source.parent.mkdir(parents=True, exist_ok=True)
            png.parent.mkdir(parents=True, exist_ok=True)
            source.write_text(content, encoding="utf-8", newline="\n")
            subprocess.run(["rsvg-convert", "-w", str(size[0]), "-h", str(size[1]), "-o", str(png), str(source)], check=True)
        assert source.read_text(encoding="utf-8") == content, source
        assert png_size(png) == size, png

    avatar = ROOT / "avatar/profile.png"
    icon = ROOT / "svg/favicon/favicon.ico"
    if not args.check:
        avatar.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "png/avatar/profile.png", avatar)
        favicon = (ROOT / "png/favicon/favicon.png").read_bytes()
        ico = struct.pack("<HHH", 0, 1, 1) + struct.pack("<BBBBHHII", 0, 0, 0, 0, 1, 32, len(favicon), 22) + favicon
        icon.write_bytes(ico)
    assert avatar.read_bytes() == (ROOT / "png/avatar/profile.png").read_bytes()
    assert icon.read_bytes() == struct.pack("<HHH", 0, 1, 1) + struct.pack("<BBBBHHII", 0, 0, 0, 0, 1, 32, (ROOT / "png/favicon/favicon.png").stat().st_size, 22) + (ROOT / "png/favicon/favicon.png").read_bytes()
    print(f"TDM Research: {len(files)} SVG/PNG pairs validated; check={args.check}")


if __name__ == "__main__":
    main()
