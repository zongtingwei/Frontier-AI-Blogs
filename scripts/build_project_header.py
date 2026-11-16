"""Extend the original two-company SVG header with all six publisher marks."""
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
LABELS = [('openai', 'OpenAI'), ('anthropic', 'Anthropic'), ('google', 'Google'),
          ('qwen', 'Alibaba Qwen'), ('tencent', 'Tencent Hunyuan'), ('bytedance', 'ByteDance Seed')]
ET.register_namespace('', 'http://www.w3.org/2000/svg')


def build():
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340" role="img" aria-labelledby="title desc">',
        '<title id="title">Frontier AI Blogs</title>',
        '<desc id="desc">OpenAI, Anthropic, Google, Alibaba Qwen, Tencent Hunyuan and ByteDance Seed.</desc>',
        '<defs><linearGradient id="paper"><stop stop-color="#f0f8f4"/><stop offset=".5" stop-color="#faf9f6"/><stop offset="1" stop-color="#fcf0e8"/></linearGradient></defs>',
        '<rect width="1200" height="340" rx="24" fill="url(#paper)"/>']
    for index, (publisher, label) in enumerate(LABELS):
        center = 160 + index * 176
        tile = ET.fromstring((ROOT / f'assets/logos/cards/{publisher}.svg').read_text())
        tile.attrib.update(x=str(center - 44), y='56', width='88', height='88')
        parts += [ET.tostring(tile, encoding='unicode'),
            f'<text x="{center}" y="182" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="18" font-weight="600" fill="#252b28">{label}</text>']
    parts += ['<text x="600" y="282" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-size="58" font-weight="700" letter-spacing="-1.8" fill="#202a25">Frontier AI Blogs</text>', '</svg>']
    (ROOT / 'assets/header-frontier.svg').write_text('\n'.join(parts) + '\n')


if __name__ == '__main__':
    build()
