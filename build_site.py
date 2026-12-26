"""Builds the published folder: the tracks, tracks.json (the list players read) and a page to listen to them.

Usage: python3 build_site.py <output folder>. Every .mp3 in tracks/ is listed, so adding a file and pushing publishes it.
"""
import html
import json
import shutil
import sys
import urllib.parse
from pathlib import Path

TITLE = 'Ward-Beck AI SHLOCK jingles'


def main(output: Path) -> None:
    source = Path(__file__).parent / 'tracks'
    shutil.copytree(source, output / 'tracks', dirs_exist_ok=True)
    tracks = [{'title': path.stem.replace('_', ' '), 'file': 'tracks/' + urllib.parse.quote(path.name),
               'bytes': path.stat().st_size} for path in sorted(source.glob('*.mp3'), key=lambda path: path.name.lower())]
    (output / 'tracks.json').write_text(json.dumps({'title': TITLE, 'tracks': tracks}, indent=2) + '\n')
    rows = ''.join(f'<li><p>{html.escape(track["title"])}</p><audio controls preload="none" src="{track["file"]}"></audio></li>\n'
                   for track in tracks)
    (output / 'index.html').write_text(
        f'<!doctype html>\n<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">\n'
        f'<title>{TITLE}</title>\n<h1>{TITLE}</h1>\n<p>Sample tracks.</p>\n<ul>\n{rows}</ul>\n</html>\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
