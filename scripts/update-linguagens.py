"""Refresh the profile card: python3 scripts/update-linguagens.py"""
from collections import Counter
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import Request, urlopen

OWNER = "pedrocatapano"
ROOT = Path(__file__).resolve().parents[1]
COLORS = {
    "TypeScript": "#57A5FF", "Python": "#F6CB62", "CSS": "#B29AFF",
    "PLpgSQL": "#54D3BB", "HTML": "#FF927D", "JavaScript": "#EDE365",
}
EXTRA_COLORS = ("#FFA1C2", "#97D877", "#F6AA78", "#A6C8FF", "#D6ADFF")


def github(path):
    req = Request(f"https://api.github.com/{path}", headers={
        "Accept": "application/vnd.github+json", "User-Agent": "profile-language-card",
    })
    with urlopen(req, timeout=20) as response:
        return json.load(response)


def language_counts():
    data = Counter()
    page = 1
    while True:
        repos = github(f"users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        for repo in repos:
            if repo["fork"] or repo["archived"] or repo["private"] or repo["name"].lower() == OWNER:
                continue
            data.update(github(f"repos/{OWNER}/{quote(repo['name'], safe='')}/languages"))
        if len(repos) < 100:
            return data
        page += 1


def render(data):
    ranked = sorted(((name, size) for name, size in data.items() if size > 0),
                    key=lambda pair: (-pair[1], pair[0]))
    if not ranked:
        raise ValueError("No language data; the existing card was not changed.")
    total = sum(size for _, size in ranked)
    visible = ranked[:8]
    percent = lambda size: f"{size / total:.1%}".replace(".", ",")
    alt = "Distribuição do código: " + "; ".join(
        f"{name} {percent(size)}" for name, size in visible
    ) + "."
    other = sum(size for _, size in ranked[8:])
    if other:
        alt += f" Outras linguagens: {percent(other)}."
    height = 68 + 31 * ((len(visible) + 1) // 2)
    display_height = round(height * 0.8)
    tags = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="496" height="{display_height}" viewBox="0 0 620 {height}" role="img" aria-labelledby="title description">',
        '<title id="title">Linguagens mais usadas</title>',
        f'<desc id="description">{escape(alt)}</desc>',
        f'<rect x="0.5" y="0.5" width="619" height="{height - 1}" rx="18" fill="#111A2A" stroke="#32435C"/>',
        '<defs><clipPath id="bar"><rect x="28" y="22" width="564" height="10" rx="5"/></clipPath></defs>',
        '<g clip-path="url(#bar)">',
    ]
    colors = [COLORS.get(name, EXTRA_COLORS[i % len(EXTRA_COLORS)])
              for i, (name, _) in enumerate(visible)]
    offset = 0
    for (_, size), color in zip(visible + ([("", other)] if other else []),
                               colors + (["#77859D"] if other else [])):
        left = 28 + 564 * offset / total
        offset += size
        right = 28 + 564 * offset / total
        tags.append(f'<rect x="{left:.6f}" y="22" width="{right-left:.6f}" height="10" fill="{color}"/>')
    tags += ['</g>', '<g font-family="system-ui, -apple-system, Segoe UI, sans-serif">']
    for i, ((name, size), color) in enumerate(zip(visible, colors)):
        x = 28 + 289 * (i % 2)
        y = 66 + 31 * (i // 2)
        tags += [
            f'<circle cx="{x+5}" cy="{y-4}" r="4" fill="{color}"/>',
            f'<text x="{x+18}" y="{y}" fill="#E6EDF8" font-size="15">{escape(name)}</text>',
            f'<text x="{x+262}" y="{y}" fill="#E6EDF8" font-size="15" font-weight="700" text-anchor="end">{percent(size)}</text>',
        ]
    tags += ["</g>", "</svg>", ""]
    return "\n".join(tags), alt


def main():
    svg, alt = render(language_counts())
    readme = ROOT / "README.md"
    original = readme.read_text(encoding="utf-8")
    revised, count = re.subn(
        r'(<img [^>\n]*src="assets/linguagens\.svg" alt=")[^"]*(" */>)',
        lambda match: match[1] + escape(alt, quote=True) + match[2],
        original,
    )
    if count != 1:
        raise ValueError("Could not uniquely locate the card in README.md.")
    (ROOT / "assets" / "linguagens.svg").write_text(svg, encoding="utf-8")
    readme.write_text(revised, encoding="utf-8")


if __name__ == "__main__":
    main()
