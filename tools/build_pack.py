"""skill-src/ から配布物を作る。

出力:
  downloads/insta-ai-all.zip     README.md・全部入り_アプリ用.md・insta-ai-create/・insta-ai-safety/
  downloads/insta-ai-create.zip  insta-ai-create/ のみ
  downloads/README_全部入り.md    README.md の写し（サイトから先に読む用）
  downloads/全部入り_アプリ用.md  アプリに添付する1ファイル版
  downloads/my-style.md          外注編集の型づくり（パソコン専用・別配布）
  skill-bundle.json              サイトのコピー用（SKILL.md と references）
index.html の資料数と zip の大きさ表示もここで合わせる。

使い方: python3 tools/build_pack.py   （リポジトリ直下で）
"""
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'skill-src'
DL = ROOT / 'downloads'
FIXED_TIME = (2026, 12, 4, 0, 0, 0)


def files_under(base: Path, sub: str):
    return sorted(p for p in (base / sub).rglob('*') if p.is_file() and p.name != '.DS_Store')


def write_zip(path: Path, entries):
    """entries: [(arcname, Path)]。時刻を固定して、同じ中身なら同じ zip になるようにする。"""
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for arc, src in entries:
            info = zipfile.ZipInfo(arc, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if src.suffix == '.sh' else 0o644) << 16
            z.writestr(info, src.read_bytes())


def main():
    create = [(p.relative_to(SRC).as_posix(), p) for p in files_under(SRC, 'insta-ai-create')]
    safety = [(p.relative_to(SRC).as_posix(), p) for p in files_under(SRC, 'insta-ai-safety')]
    top = [('README.md', SRC / 'README.md'), ('全部入り_アプリ用.md', SRC / '全部入り_アプリ用.md')]
    all_entries = top + create + safety

    write_zip(DL / 'insta-ai-all.zip', all_entries)
    write_zip(DL / 'insta-ai-create.zip', create)
    shutil.copyfile(SRC / 'README.md', DL / 'README_全部入り.md')
    shutil.copyfile(SRC / '全部入り_アプリ用.md', DL / '全部入り_アプリ用.md')
    shutil.copyfile(SRC / 'separate' / 'my-style.md', DL / 'my-style.md')

    refs_dir = SRC / 'insta-ai-create' / 'references'
    refs = {p.name: p.read_text(encoding='utf-8') for p in sorted(refs_dir.glob('*.md'))}
    bundle = {'skill': (SRC / 'insta-ai-create' / 'SKILL.md').read_text(encoding='utf-8'), 'references': refs}
    (ROOT / 'skill-bundle.json').write_text(json.dumps(bundle, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    # サイトの表示を中身に合わせる
    size_kb = round((DL / 'insta-ai-all.zip').stat().st_size / 1024)
    html_path = ROOT / 'index.html'
    html = html_path.read_text(encoding='utf-8')
    html = re.sub(r'(<span id="allpack-size">)[^<]*(</span>)', rf'\g<1>約{size_kb}KB・全{len(all_entries)}ファイル。\g<2>', html)
    html = re.sub(r'(<b data-skillcount="refs">)\d+', rf'\g<1>{len(refs)}', html)
    html = re.sub(r'(<span data-skillcount="refs">)\d+', rf'\g<1>{len(refs)}', html)
    html = re.sub(r'(<span data-skillcount="total">)\d+', rf'\g<1>{len(create)}', html)
    html_path.write_text(html, encoding='utf-8')

    print(f'insta-ai-all.zip {size_kb}KB {len(all_entries)} files / insta-ai-create.zip '
          f'{round((DL / "insta-ai-create.zip").stat().st_size / 1024)}KB {len(create)} files / references {len(refs)}')


if __name__ == '__main__':
    main()
