# -*- coding: utf-8 -*-
"""Profil README'sindeki sabit terminal temalı SVG'leri assets/ klasörüne üretir.

Çalıştırma:  python scripts/varliklar.py
Metinleri değiştirmek için aşağıdaki veri bölümünü düzenleyip tekrar çalıştırman yeterli.
"""
import os
from xml.sax.saxutils import escape as e

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")

# ------------------------------------------------------------------ veri
NAME = "Şükrü Berke Keklicek"
EMAIL = "berkethe@gmail.com"
GH = "github.com/BerkeKeklicek"

NEOFETCH = [
    ("Ad", NAME),
    ("Rol", "Bilgisayar Mühendisliği öğrencisi · 4. sınıf"),
    ("Okul", "Selçuk Üniversitesi, Teknoloji Fakültesi"),
    ("Konum", "Afyonkarahisar, Türkiye"),
    ("Odak", "Flutter · Türkçe NLP · Gerçek zamanlı AI"),
    ("Deneyim", "Teklif Bilişim · Flutter stajı"),
    ("Diller", "Türkçe · İngilizce · Almanca"),
    ("Uptime", "2023'ten beri kod yazıyor"),
    ("Durum", "Staj & junior rollere açık"),
]

LOG = [  # (hash, etiket, başlık, açıklama)
    ("a3f9c21", "HEAD -> devam", "Afet sonrası çevrimdışı Türkçe bilgi erişim düğümü",
     "TÜBİTAK 2209-A başvurusu hazırlanıyor · Python · düşük enerjili donanım"),
    ("7be41d0", "2026", "Work and Travel USA · 4 ay, ABD",
     "İngilizce iletişim, çok kültürlü ekiplerle çalışma, sorumluluk alma"),
    ("52c8e9a", "2025", "Teklif Bilişim · Stajyer Yazılım Geliştirici",
     "Flutter & Dart ile mobil projeler; sqflite destekli e-ticaret uygulaması"),
    ("19d0b7e", "2024", "TÜBİTAK 2209-A · seyahat, etkinlik ve ulaşım uygulaması",
     "Flutter · Firebase · Google Maps API · REST API"),
    ("0e1a2f4", "2023", "Selçuk Üniversitesi · Bilgisayar Mühendisliği",
     "İlk commit: C++ ile programlamaya giriş"),
]

SKILLS = [
    ("diller", "C · C++ · Java · Python · C# · Dart · JavaScript"),
    ("mobil", "Flutter · Android · Riverpod · Provider · Hive · sqflite"),
    ("web-backend", "React · FastAPI · ASP.NET Core MVC · REST API · Git"),
    ("veri", "SQL · SQLite · SQL Server · Firebase · MongoDB · PL/SQL"),
    ("yapay-zeka", "Scikit-learn · Pandas · NLTK · Transformers · OCR"),
]

PROJECTS = [
    dict(slug="replikai", name="ReplikAI Pro",
         lines=["Oyun dosyalarına dokunmadan altyazı, HUD ve",
                "menüleri OCR ile okuyup gerçek zamanlı Türkçeye",
                "çeviren, çeviriyi oyunun üstünde gösteren motor."],
         hi="DLL enjeksiyonu yok · anti-cheat güvenli",
         stack="python pyside6 rapidocr onnx"),
    dict(slug="iskur", name="İŞKUR Gençlik Otomasyonu",
         lines=["İŞKUR Gençlik Programı öğrencilerinin planlama,",
                "yoklama, izin ve puantaj süreçlerini tek",
                "merkezden yöneten kurumsal web otomasyonu."],
         hi="30 sn dinamik karekod yoklama · 11 resmi rapor",
         stack="asp.net-core .net10 ef-core sql-server"),
    dict(slug="sms", name="Türkçe SMS Sınıflandırma",
         lines=["Türkçe SMS'lerde spam tespiti ve 6 kategorili",
                "(bahis, banka, e-ticaret, kamu, otp, kişisel)",
                "semantik sınıflandırma yapan uçtan uca sistem."],
         hi="TF-IDF + LinearSVC · BERT ile karşılaştırma",
         stack="python scikit-learn fastapi react"),
    dict(slug="eticaret", name="E-Ticaret Uygulaması",
         lines=["Kayıt, ürün listeleme, sepet, favoriler ve",
                "sipariş geçmişi içeren çapraz platform mobil",
                "alışveriş uygulaması; staj döneminde geliştirildi."],
         hi="MVVM mimarisi · Provider · yerel SQLite",
         stack="flutter dart provider sqflite dio"),
]

BANNERS = [
    ("hakkimda", "cat hakkimda.md"),
    ("kariyer", "git log kariyer"),
    ("yetenekler", "ls yetenekler/"),
    ("projeler", "ls projeler/"),
    ("istatistik", "gh stats"),
    ("iletisim", "iletisim --goster"),
]

# ------------------------------------------------------------------ stil
STYLE = (".m{font-family:'Cascadia Code','JetBrains Mono',Consolas,'Courier New',monospace;fill:#e6edf3}"
         ".p{fill:#7ee787}.a{fill:#ffb454}.c{fill:#8b949e}.b{fill:#79c0ff}.r{fill:#ff7b72}"
         ".l{opacity:0;animation:f .01s forwards}@keyframes f{to{opacity:1}}"
         ".cur{animation:k 1s steps(1) infinite}@keyframes k{50%{opacity:0}}"
         "@media (prefers-reduced-motion:reduce){.l{animation:none;opacity:1}.cur{animation:none}}")
PROMPT = '<tspan class="p">➜</tspan> <tspan class="b">{d}</tspan> '


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(label)}"><title>{e(label)}</title><style>{STYLE}</style>{body}</svg>\n')


def window(w, h, title):
    return (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="10" fill="#0d1117" stroke="#30363d"/>'
            f'<path d="M1 11a10 10 0 0 1 10-10h{w-22}a10 10 0 0 1 10 10v21H1z" fill="#161b22"/>'
            f'<path d="M1 32H{w-1}" stroke="#30363d"/>'
            '<circle cx="20" cy="16.5" r="6" fill="#ff5f56"/><circle cx="40" cy="16.5" r="6" fill="#ffbd2e"/>'
            '<circle cx="60" cy="16.5" r="6" fill="#27c93f"/>'
            f'<text x="{w/2}" y="21" class="m c" font-size="12" text-anchor="middle">{e(title)}</text>')


def at(delay, inner):
    """İçeriği verilen gecikmeyle beliren bir gruba sarar."""
    return f'<g class="l" style="animation-delay:{delay:.2f}s">{inner}</g>'


def write(fname, content):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(content)


# ------------------------------------------------------------------ parçalar
LETTERS = {
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
}


def hero():
    W, H = 840, 384
    b = window(W, H, "berke@keklicek: ~")
    b += at(.2, f'<text x="28" y="62" class="m" font-size="15">{PROMPT.format(d="~")}neofetch</text>')
    # piksel logo
    b += '<defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd27a"/>' \
         '<stop offset="1" stop-color="#ff8f40"/></linearGradient></defs>'
    px, gap, x0, y0 = 13, 2, 36, 96
    for row in range(7):
        cells = ""
        for li, ch in enumerate("SBK"):
            for col, v in enumerate(LETTERS[ch][row]):
                if v == "#":
                    x = x0 + (li * 6 + col) * (px + gap)
                    cells += f'<rect x="{x}" y="{y0 + row*(px+gap)}" width="{px}" height="{px}" rx="2" fill="url(#lg)"/>'
        b += at(.5 + row * .07, cells)
    # renk paleti
    pal = ["#ff7b72", "#ffb454", "#7ee787", "#79c0ff", "#d2a8ff", "#56d4dd", "#e6edf3", "#484f58"]
    b += at(1.2, "".join(f'<rect x="{36 + i*30}" y="236" width="26" height="14" rx="2" fill="{c}"/>'
                        for i, c in enumerate(pal)))
    b += at(1.2, '<text x="36" y="280" class="m c" font-size="12">"Öğren, geliştir, paylaş, tekrarla."</text>')
    # bilgi sütunu
    X = 330
    b += at(.6, f'<text x="{X}" y="96" class="m p" font-size="16" font-weight="700">berke<tspan class="m">@</tspan>keklicek</text>'
                f'<path d="M{X} 106h174" stroke="#8b949e" stroke-dasharray="3 3"/>')
    for i, (k, v) in enumerate(NEOFETCH):
        y = 132 + i * 24
        b += at(.75 + i * .1, f'<text x="{X}" y="{y}" class="m" font-size="14"><tspan class="a" font-weight="700">{e(k)}</tspan>'
                              f'<tspan x="{X+92}">{e(v)}</tspan></text>')
    b += at(1.8, f'<text x="28" y="{H-24}" class="m" font-size="15">{PROMPT.format(d="~")}</text>'
                 f'<rect class="cur" x="60" y="{H-37}" width="9" height="17" fill="#e6edf3"/>')
    return svg(W, H, f"{NAME} · " + " · ".join(f"{k}: {v}" for k, v in NEOFETCH[1:]), b)


def banner(no, cmd):
    b = '<rect x=".5" y=".5" width="839" height="47" rx="8" fill="#0d1117" stroke="#30363d"/>'
    b += (f'<text x="24" y="30" class="m" font-size="16"><tspan class="c">// {no:02d}</tspan>   '
          f'<tspan class="p">➜</tspan> <tspan class="a" font-weight="700">{e(cmd)}</tspan></text>')
    b += '<text x="816" y="30" class="m c" font-size="12" text-anchor="end">berke@keklicek</text>'
    return svg(840, 48, cmd, b)


def kariyer():
    W = 840
    top, step = 98, 56
    H = top + step * len(LOG) - 10
    b = window(W, H, "~/kariyer")
    b += at(.2, f'<text x="28" y="64" class="m" font-size="14">{PROMPT.format(d="~/kariyer")}git log --graph --oneline</text>')
    b += f'<path d="M40 {top-6}V{top + step*(len(LOG)-1)}" stroke="#7ee787" stroke-width="2" stroke-opacity=".5"/>'
    for i, (h, tag, title, sub) in enumerate(LOG):
        y = top + i * step
        tagcls = "p" if tag.startswith("HEAD") else "b"
        node = (f'<circle cx="40" cy="{y-5}" r="6" fill="#0d1117" stroke="#7ee787" stroke-width="2"/>'
                + (f'<circle cx="40" cy="{y-5}" r="2.5" fill="#7ee787"/>' if i == 0 else ""))
        txt = (f'<text x="60" y="{y}" class="m" font-size="14"><tspan class="a">{h}</tspan> '
               f'<tspan class="{tagcls}">({e(tag)})</tspan> {e(title)}</text>'
               f'<text x="60" y="{y+21}" class="m c" font-size="12.5">{e(sub)}</text>')
        b += at(.5 + i * .25, node + txt)
    return svg(W, H, "Kariyer: " + "; ".join(f"{t[1]}: {t[2]}" for t in LOG), b)


def yetenekler():
    W, H = 840, 80 + 30 * len(SKILLS) + 12
    b = window(W, H, "~/yetenekler")
    b += at(.2, f'<text x="28" y="64" class="m" font-size="14">{PROMPT.format(d="~")}ls -l yetenekler/</text>')
    for i, (k, v) in enumerate(SKILLS):
        y = 98 + 30 * i
        b += at(.5 + .2 * i, f'<text x="28" y="{y}" class="m" font-size="14"><tspan class="c">drwxr-xr-x</tspan>  '
                             f'<tspan class="b" font-weight="700">{e(k)}/</tspan></text>'
                             f'<text x="290" y="{y}" class="m" font-size="14">{e(v)}</text>')
    return svg(W, H, "Yetenekler: " + "; ".join(f"{k}: {v}" for k, v in SKILLS), b)


def kart(p):
    W, H = 412, 258
    b = window(W, H, f"~/projeler/{p['slug']}")
    b += '<text x="22" y="62" class="m c" font-size="12"># README.md</text>'
    b += f'<text x="22" y="90" class="m a" font-size="18" font-weight="700">{e(p["name"])}</text>'
    for j, ln in enumerate(p["lines"]):
        b += f'<text x="22" y="{118 + j*19}" class="m" font-size="12">{e(ln)}</text>'
    b += f'<text x="22" y="190" class="m" font-size="12"><tspan class="p">★</tspan> {e(p["hi"])}</text>'
    b += '<path d="M22 206H390" stroke="#30363d"/>'
    b += f'<text x="22" y="230" class="m" font-size="12"><tspan class="p">stack:</tspan> <tspan class="b">{e(p["stack"])}</tspan></text>'
    b += '<text x="390" y="230" class="m c" font-size="12" text-anchor="end">aç →</text>'
    return svg(W, H, f'{p["name"]}: {" ".join(p["lines"])} {p["hi"]}', b)


def baglanti(kind, val, cmd):
    b = '<rect x=".5" y=".5" width="411" height="71" rx="10" fill="#0d1117" stroke="#30363d"/>'
    b += f'<text x="22" y="29" class="m c" font-size="11"># {e(kind)}</text>'
    b += f'<text x="22" y="53" class="m" font-size="15"><tspan class="p">➜</tspan> {cmd} <tspan class="a">{e(val)}</tspan></text>'
    return svg(412, 72, f"{kind}: {val}", b)


def kapanis():
    W, H = 840, 150
    b = window(W, H, "berke@keklicek: ~")
    b += at(.2, f'<text x="28" y="62" class="m" font-size="14">{PROMPT.format(d="~")}exit</text>')
    b += at(.6, '<text x="28" y="88" class="m c" font-size="14">logout</text>')
    b += at(.9, '<text x="28" y="114" class="m" font-size="14">Uğradığın için teşekkürler. Bir projede birlikte çalışmak istersen <tspan class="a">e-posta</tspan> at.</text>')
    b += at(1.2, '<text x="28" y="136" class="m c" font-size="12">[İşlem tamamlandı]</text>')
    return svg(W, H, "Uğradığın için teşekkürler. Bir projede birlikte çalışmak istersen e-posta at.", b)


if __name__ == "__main__":
    write("hero.svg", hero())
    for no, (slug, cmd) in enumerate(BANNERS, 1):
        write(f"b-{slug}.svg", banner(no, cmd))
    write("kariyer.svg", kariyer())
    write("yetenekler.svg", yetenekler())
    for p in PROJECTS:
        write(f"proje-{p['slug']}.svg", kart(p))
    write("eposta.svg", baglanti("e-posta", EMAIL, "mail"))
    write("github.svg", baglanti("github", GH, "open"))
    write("kapanis.svg", kapanis())
    print("assets/ güncellendi")
