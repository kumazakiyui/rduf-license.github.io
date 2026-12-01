"""Jekyll を使わずにサイトを簡易プレビューするスクリプト。

GitHub Pages 本番は Jekyll でビルドされます。このスクリプトは Ruby 環境がない場合の
確認用で、Liquid（python-liquid）と Markdown（python-markdown）でおおよそ同じ HTML を
_preview/ に出力します。

    pip install "python-liquid>=3" markdown pyyaml
    python tools/preview.py
"""
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml
from liquid import Environment

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_preview"
PAGES = ["index.md", "guideline.md", "cases.html", "faq.html", "outputs.md"]
FM = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def split_front_matter(text):
    m = FM.match(text)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


def main():
    config = yaml.safe_load((ROOT / "_config.yml").read_text(encoding="utf-8"))
    data = {p.stem: yaml.safe_load(p.read_text(encoding="utf-8")) for p in (ROOT / "_data").glob("*.yml")}
    site = dict(config, data=data)
    # プレビューは file:// で開くため、相対リンクを index.html に解決する
    out_root = OUT.as_uri()

    env = Environment()

    def relative_url(_ctx, path):
        path = str(path)
        if path.endswith("/"):
            return out_root + path + "index.html"
        return out_root + path

    env.filters["relative_url"] = relative_url
    layout = env.parse((ROOT / "_layouts/default.html").read_text(encoding="utf-8"))

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")

    for name in PAGES:
        fm, body = split_front_matter((ROOT / name).read_text(encoding="utf-8"))
        html = env.parse(body).render({"site": site, "page": fm})
        if name.endswith(".md"):
            html = markdown.markdown(html, extensions=["extra"])
        page_html = layout.render({"site": site, "page": fm, "content": html})
        permalink = fm.get("permalink") or ("/" if name.startswith("index") else "/" + Path(name).stem + "/")
        dest = OUT / permalink.strip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page_html, encoding="utf-8")
        print("wrote", dest.relative_to(ROOT))


if __name__ == "__main__":
    sys.exit(main())
