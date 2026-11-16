"""Wrap original marks in equal SVG viewports for GitHub Markdown.

The original images remain unchanged. Viewboxes exclude only their blank
surrounds, retain a safety margin, and fit each complete mark proportionally.
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'assets/logos'
MARKS = {
    'openai': ('openai.svg', 'image/svg+xml', 41, 41, (0, 0, 41, 41)),
    'anthropic': ('anthropic.svg', 'image/svg+xml', 35, 24, (0, 0, 35, 24)),
    'google': ('google.jpeg', 'image/jpeg', 678, 452, (156, 35, 376, 382)),
    'qwen': ('qwen.png', 'image/png', 225, 225, (5, 5, 215, 215)),
    'tencent': ('tencent.png', 'image/png', 225, 225, (0, 0, 225, 225)),
    'bytedance': ('bytedance.png', 'image/png', 544, 564, (88, 126, 355, 312)),
}


def build():
    folder = ROOT / 'cards'
    folder.mkdir(exist_ok=True)
    for company, (file, mime, width, height, box) in MARKS.items():
        data = base64.b64encode((ROOT / file).read_bytes()).decode()
        viewbox = ' '.join(map(str, box))
        (folder / f'{company}.svg').write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">\n'
            '<rect x="0.5" y="0.5" width="63" height="63" rx="10" fill="#fff" stroke="#d0d7de"/>\n'
            f'<svg x="10" y="10" width="44" height="44" viewBox="{viewbox}" preserveAspectRatio="xMidYMid meet">\n'
            f'<image width="{width}" height="{height}" href="data:{mime};base64,{data}"/>\n'
            '</svg>\n</svg>\n')


if __name__ == '__main__':
    build()
