# -*- coding: utf-8 -*-
"""GitHub verilerinden terminal temalı assets/istatistik.svg üretir.

GitHub Actions her gün çalıştırır (.github/workflows/istatistik.yml).
GITHUB_TOKEN varsa son bir yıldaki katkı sayısı da eklenir.
"""
import datetime as dt
import json
import os
import urllib.request
from xml.sax.saxutils import escape as e

USER = os.environ.get("GH_USER", "BerkeKeklicek")
TOKEN = os.environ.get("GITHUB_TOKEN")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Kod sayılmayan (işaretleme / derleme iskeleti) diller
SKIP = {"HTML", "CSS", "CMake", "Batchfile", "Swift", "Objective-C", "Makefile", "Dockerfile"}
COLORS = {"Python": "#3572A5", "Dart": "#00B4AB", "C#": "#178600", "JavaScript": "#f1e05a",
          "C++": "#f34b7d", "TSQL": "#e38c00", "Java": "#b07219", "C": "#555555", "Kotlin": "#A97BFF"}


def get(url, data=None):
    req = urllib.request.Request(url, data=data, headers={"Accept": "application/vnd.github+json",
                                                          "User-Agent": "profile-stats"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def contributions():
    if not TOKEN:
        return None
    q = {"query": 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}',
         "variables": {"u": USER}}
    try:
        d = get("https://api.github.com/graphql", json.dumps(q).encode())
        return d["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    except Exception:
        return None


def main():
    user = get(f"https://api.github.com/users/{USER}")
    repos = [r for r in get(f"https://api.github.com/users/{USER}/repos?per_page=100")
             if not r["fork"] and r["name"].lower() != USER.lower()]
    stars = sum(r["stargazers_count"] for r in repos)
    langs = {}
    for r in repos:
        for k, v in get(r["languages_url"]).items():
            # Flutter projelerindeki platform iskeleti (C++, Swift…) Dart dışında sayılmaz
            if k in SKIP or (r["language"] == "Dart" and k != "Dart"):
                continue
            langs[k] = langs.get(k, 0) + v
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: -x[1])[:6]
    contrib = contributions()

    rows = [("repolar", str(len(repos)))]
    if stars:  # 0 yıldızı göstermeye gerek yok
        rows.append(("yıldızlar", str(stars)))
    rows.append(("takipçiler", str(user["followers"])))
    if contrib is not None:
        rows.append(("katkılar (1 yıl)", str(contrib)))
    rows.append(("güncellendi", dt.date.today().strftime("%d.%m.%Y")))

    W, H = 840, 96 + max(len(rows), len(top)) * 28 + 14
    s = ".m{font-family:'Cascadia Code','JetBrains Mono',Consolas,'Courier New',monospace;fill:#e6edf3}" \
        ".p{fill:#7ee787}.a{fill:#ffb454}.c{fill:#8b949e}.b{fill:#79c0ff}"
    b = (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="10" fill="#0d1117" stroke="#30363d"/>'
         f'<path d="M1 11a10 10 0 0 1 10-10h{W-22}a10 10 0 0 1 10 10v21H1z" fill="#161b22"/>'
         f'<path d="M1 32H{W-1}" stroke="#30363d"/>'
         '<circle cx="20" cy="16.5" r="6" fill="#ff5f56"/><circle cx="40" cy="16.5" r="6" fill="#ffbd2e"/>'
         '<circle cx="60" cy="16.5" r="6" fill="#27c93f"/>'
         f'<text x="{W/2}" y="21" class="m c" font-size="12" text-anchor="middle">~/istatistik</text>'
         f'<text x="28" y="64" class="m" font-size="14"><tspan class="p">➜</tspan> <tspan class="b">~</tspan> gh stats --user {e(USER)}</text>'
         '<path d="M400 84V' + str(H - 22) + '" stroke="#30363d"/>')
    for i, (k, v) in enumerate(rows):
        y = 104 + i * 28
        b += (f'<text x="28" y="{y}" class="m" font-size="14"><tspan class="a" font-weight="700">{e(k)}</tspan></text>'
              f'<text x="370" y="{y}" class="m" font-size="14" text-anchor="end">{e(v)}</text>')
    for i, (k, v) in enumerate(top):
        y = 104 + i * 28
        pct = 100 * v / total
        w = max(2, round(200 * v / top[0][1]))
        col = COLORS.get(k, "#79c0ff")
        b += (f'<text x="428" y="{y}" class="m" font-size="13">{e(k)}</text>'
              f'<rect x="540" y="{y-11}" width="200" height="12" rx="3" fill="#21262d"/>'
              f'<rect x="540" y="{y-11}" width="{w}" height="12" rx="3" fill="{col}"/>'
              f'<text x="812" y="{y}" class="m c" font-size="13" text-anchor="end">{pct:.1f}%</text>')
    label = "GitHub istatistikleri: " + ", ".join(f"{k} {v}" for k, v in rows) + "; diller: " + \
            ", ".join(f"{k} %{100*v/total:.1f}" for k, v in top)
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
           f'aria-label="{e(label)}"><title>{e(label)}</title><style>{s}</style>{b}</svg>\n')
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    with open(os.path.join(ROOT, "assets", "istatistik.svg"), "w", encoding="utf-8") as f:
        f.write(out)
    print(label)


if __name__ == "__main__":
    main()
