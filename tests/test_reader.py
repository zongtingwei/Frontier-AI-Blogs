from pathlib import Path
import re
from urllib.parse import urlsplit


def test_readme_buttons_open_reader_pages_not_directories_or_internal_data():
    root = Path(__file__).resolve().parents[1]
    for name in ('README.md', 'README.en.md'):
        text = (root / name).read_text()
        targets = re.findall(r'href="([^"]+)"', text) + re.findall(r'\]\(([^)]+)\)', text)
        for target in targets:
            url = urlsplit(target)
            if url.scheme or not url.path:
                continue
            path = root / url.path
            assert path.is_file() and path.suffix == '.md', (name, target)
            assert 'state' not in path.parts, (name, target)
