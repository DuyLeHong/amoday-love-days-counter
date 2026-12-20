"""Builds index.html, vi/index.html, README.md, sitemap.xml and robots.txt for the
Amoday promo page on GitHub Pages.

Text comes from the SEO website's content files (DemNgayYeuAndroid, branch seo-site,
folder site-src/content), so both sites say the same thing.

    python3 -I tools/gen.py /path/to/site-src/content YYYY-MM-DD
"""
import html, json, os, sys

CONTENT, TODAY = sys.argv[1], sys.argv[2]
sys.path.insert(0, CONTENT)
import en, vi, posts_en, posts_vi  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://duylehong.github.io/amoday-love-days-counter/'
REPO = 'https://github.com/DuyLeHong/amoday-love-days-counter'
WEB = 'https://demngayyeu.pages.dev/'
PKG = 'com.app.demngayyeu687'
PLAY = f'https://play.google.com/store/apps/details?id={PKG}'
DEV = 'https://play.google.com/store/apps/dev?id=6952019052350836608'
IOS = 'https://apps.apple.com/app/id1421602174'
YT = {'en': 'uKfqBiAoz3o', 'vi': 'zYmrtCdHgyo'}
YT_CHANNEL = 'https://www.youtube.com/@LeHongDuyCNTT'
PRIV = 'https://duylehong.github.io/onet-game/privacy-policy-demngayyeu.html'
OTHER_LANGS = [('de', 'Deutsch'), ('fa', 'فارسی'), ('km', 'ខ្មែរ'), ('cs', 'Čeština')]
e = html.escape

U = {  # strings only this page needs
    'en': dict(web_h='Website, guides and online counter', web_p='The full Amoday website has the app in six languages, guides for couples and a free counter you can try in your browser.',
               web_btn='Open the Amoday website', try_btn='Try the love days counter online', guides='Guides for couples',
               dl_h='Download Amoday', video='Watch the video on YouTube', other='Other languages', src='This page on GitHub',
               dev='More apps from FAVAS Group on Google Play', priv='Privacy policy', home='English'),
    'vi': dict(web_h='Trang web, bài hướng dẫn và bộ đếm online', web_p='Trang web Amoday có đầy đủ thông tin về ứng dụng bằng sáu ngôn ngữ, các bài hướng dẫn cho cặp đôi và bộ đếm ngày yêu dùng thử ngay trên trình duyệt.',
               web_btn='Mở trang web Amoday', try_btn='Dùng thử bộ đếm ngày yêu online', guides='Bài viết cho cặp đôi',
               dl_h='Tải Amoday', video='Xem video trên YouTube', other='Ngôn ngữ khác', src='Trang này trên GitHub',
               dev='Các ứng dụng khác của FAVAS Group trên Google Play', priv='Chính sách quyền riêng tư', home='Tiếng Việt'),
}


def utm(u, k, sep='?'):
    return f'{u}{sep}utm_source=github&utm_medium=referral&utm_campaign=promo-{k}'


def page(k, T, P):
    u, path = U[k], T['path']
    web = WEB + path
    play = f'{PLAY}&hl={T["hl"]}&referrer=utm_source%3Dgithub%26utm_medium%3Dreferral%26utm_campaign%3Dpromo-{k}'
    ios = f'{IOS}?ct=github-{k}&mt=8'
    up = '../' if path else ''
    me = BASE + path
    feats = ''.join(f'<li><span class="ic">{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, a, b in T['feats'])
    shots = ''.join(f'<img src="{up}assets/{k}_{n}.webp" width="270" height="480" loading="lazy" alt="{e(T["alts"][tag])}">'
                    for n, tag in [(1, 'counter'), (2, 'diary'), (3, 'milestones'), (4, 'explore')])
    gl = [(g['slug'], g['title']) for g in T['guides']] + [(p['slug'], p['title']) for p in P]
    guides = ''.join(f'<li><a href="{utm(web + "guides/" + s + "/", k)}">{e(t)}</a></li>' for s, t in gl)
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a.replace("{N}+", "100,000+").replace("{N}", "100.000").replace("{A}", "7.0"))}</p></details>' for q, a in T['faq'])
    other = ' · '.join([f'<a href="{up}{"vi/" if k == "en" else ""}" hreflang="{"vi" if k == "en" else "en"}">{U["vi" if k == "en" else "en"]["home"]}</a>'] +
                       [f'<a href="{utm(WEB + c + "/", k)}" hreflang="{c}">{n}</a>' for c, n in OTHER_LANGS])
    ld = [{"@context": "https://schema.org", "@type": "MobileApplication", "name": T['app'], "alternateName": [T['old_app'], "Amoday"],
           "operatingSystem": "Android, iOS", "applicationCategory": "LifestyleApplication", "description": T['desc'],
           "image": BASE + "assets/icon-512.png", "url": web, "sameAs": [PLAY, IOS, REPO, f'https://www.youtube.com/watch?v={YT[k]}'],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
           "author": {"@type": "Organization", "name": "FAVAS Group", "url": DEV}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.replace('{N}+', '100,000+').replace('{N}', '100.000').replace('{A}', '7.0')}} for q, a in T['faq']]}]
    return f'''<!DOCTYPE html>
<html lang="{T['html']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(T['title'])}</title>
<meta name="description" content="{e(T['desc'])}">
<link rel="canonical" href="{me}">
<link rel="alternate" hreflang="en" href="{BASE}"><link rel="alternate" hreflang="vi" href="{BASE}vi/"><link rel="alternate" hreflang="x-default" href="{BASE}">
<link rel="icon" href="{up}assets/icon-512.png">
<meta property="og:type" content="website"><meta property="og:title" content="{e(T['title'])}"><meta property="og:description" content="{e(T['desc'])}">
<meta property="og:url" content="{me}"><meta property="og:image" content="{BASE}assets/og-{k}.jpg"><meta property="og:locale" content="{T['og']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-play-app" content="app-id={PKG}"><meta name="apple-itunes-app" content="app-id=1421602174">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
:root{{--p:#e8456b;--d:#2b1a22;--m:#6b5560;--bg:#fff7f9}}*{{box-sizing:border-box}}
body{{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--d);background:#fff}}
a{{color:#c22a52}}.w{{max-width:1040px;margin:0 auto;padding:0 20px}}
header.hero{{background:linear-gradient(160deg,#ffe3ea,#fff7f9);padding:48px 0 40px;text-align:center}}
.hero img.icon{{border-radius:24%;box-shadow:0 8px 24px #e8456b33}}h1{{font-size:clamp(28px,5vw,44px);line-height:1.2;margin:16px 0 8px}}
.lead{{font-size:19px;color:var(--m);max-width:680px;margin:0 auto 20px}}
.btns{{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin:18px 0}}
.btn{{display:inline-block;padding:12px 22px;border-radius:999px;background:var(--p);color:#fff;text-decoration:none;font-weight:600}}
.btn.alt{{background:#fff;color:var(--p);border:2px solid var(--p)}}
section{{padding:40px 0}}section:nth-of-type(even){{background:var(--bg)}}h2{{font-size:28px;margin:0 0 18px}}
ul.feats{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:16px}}
ul.feats li{{background:#fff;border:1px solid #f3d3dc;border-radius:16px;padding:16px}}ul.feats h3{{margin:6px 0;font-size:18px}}ul.feats p{{margin:0;color:var(--m);font-size:15px}}.ic{{font-size:26px}}
.shots{{display:flex;gap:14px;overflow-x:auto;padding-bottom:8px}}.shots img{{flex:0 0 auto;width:220px;height:auto;border-radius:18px;border:1px solid #eee}}
.vid{{display:block;max-width:640px;position:relative}}.vid img{{width:100%;border-radius:14px;display:block}}
.vid span{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:64px;color:#fff;text-shadow:0 2px 12px #0008}}
ul.guides{{columns:2 300px;padding-left:20px}}ul.guides li{{margin:0 0 8px}}
details{{border-bottom:1px solid #f0d6dd;padding:10px 0}}summary{{cursor:pointer;font-weight:600}}
footer{{padding:28px 0;font-size:14px;color:var(--m);text-align:center}}
</style></head><body>
<header class="hero"><div class="w">
<img class="icon" src="{up}assets/icon-512.png" width="112" height="112" alt="Amoday">
<h1>{e(T['app'])}</h1>
<p class="lead">{e(T['desc'])}</p>
<div class="btns"><a class="btn" href="{e(play)}" rel="noopener">▶ {e(T['cta'])}</a><a class="btn" href="{e(ios)}" rel="noopener">{e(T['ios_btn'])}</a><a class="btn alt" href="{e(utm(web, k))}">{e(u['web_btn'])}</a></div>
<p>{e(T['free'])}</p>
</div></header>
<main>
<section><div class="w"><h2>{e(T['about_h'])}</h2><p>{e(T['about'])}</p></div></section>
<section><div class="w"><h2>{e(T['feat_h'])}</h2><ul class="feats">{feats}</ul></div></section>
<section><div class="w"><h2>{e(T['shots_h'])}</h2><div class="shots">{shots}</div></div></section>
<section><div class="w"><h2>{e(T['video_h'])}</h2>
<a class="vid" href="https://www.youtube.com/watch?v={YT[k]}" rel="noopener"><img src="{up}assets/video-{k}.webp" width="640" height="360" loading="lazy" alt="{e(T['video_title'])}"><span>▶</span></a>
<p><a href="https://www.youtube.com/watch?v={YT[k]}" rel="noopener">{e(u['video'])}</a> · <a href="{YT_CHANNEL}" rel="noopener">YouTube @LeHongDuyCNTT</a></p></div></section>
<section><div class="w"><h2>{e(u['web_h'])}</h2><p>{e(u['web_p'])}</p>
<div class="btns" style="justify-content:flex-start"><a class="btn" href="{e(utm(web, k))}">{e(u['web_btn'])}</a><a class="btn alt" href="{e(utm(web + 'try/', k))}">{e(u['try_btn'])}</a></div>
<h3>{e(u['guides'])}</h3><ul class="guides">{guides}</ul></div></section>
<section><div class="w"><h2>{e(T['faq_h'])}</h2>{faq}</div></section>
<section><div class="w" style="text-align:center"><h2>{e(T['final_h'])}</h2><p>{e(T['final_p'])}</p>
<div class="btns"><a class="btn" href="{e(play)}" rel="noopener">▶ Google Play</a><a class="btn" href="{e(ios)}" rel="noopener">App Store</a></div></div></section>
</main>
<footer><div class="w"><p>{e(u['other'])}: {other}</p>
<p><a href="{e(utm(web, k))}">demngayyeu.pages.dev</a> · <a href="{PLAY}" rel="noopener">Google Play</a> · <a href="{IOS}" rel="noopener">App Store</a> · <a href="{DEV}" rel="noopener">{e(u['dev'])}</a> · <a href="{PRIV}" rel="nofollow">{e(u['priv'])}</a> · <a href="{REPO}">{e(u['src'])}</a></p>
<p>{e(T['brand'].replace('{Y}', TODAY[:4]))}</p></div></footer>
</body></html>
'''


def readme():
    E, V = en.T, vi.T
    gl = [(g['slug'], g['title']) for g in E['guides']] + [(p['slug'], p['title']) for p in posts_en.P]
    feats = '\n'.join(f'- {i} **{a}**: {b}' for i, a, b in E['feats'])
    guides = '\n'.join(f'- [{t}]({WEB}guides/{s}/)' for s, t in gl)
    return f'''<p align="center"><img src="assets/icon-512.png" width="120" alt="Amoday icon"></p>

# Amoday: Love Days Counter

{E['desc']}

[![Get it on Google Play](https://img.shields.io/badge/Google_Play-Download-34A853?logo=googleplay&logoColor=white)]({PLAY}&referrer=utm_source%3Dgithub%26utm_medium%3Dreadme)
[![Download on the App Store](https://img.shields.io/badge/App_Store-Download-0D96F6?logo=appstore&logoColor=white)]({IOS}?ct=github-readme&mt=8)
[![Website](https://img.shields.io/badge/Website-demngayyeu.pages.dev-e8456b)]({WEB})

**Website:** [demngayyeu.pages.dev]({WEB}) · **Try online:** [Love days counter]({WEB}try/) · **Promo page:** [{BASE}]({BASE})

<p align="center">
<img src="assets/en_1.webp" width="200" alt="{E['alts']['counter']}"> <img src="assets/en_2.webp" width="200" alt="{E['alts']['diary']}"> <img src="assets/en_3.webp" width="200" alt="{E['alts']['milestones']}"> <img src="assets/en_4.webp" width="200" alt="{E['alts']['explore']}">
</p>

## {E['about_h']}

{E['about']}

## {E['feat_h']}

{feats}

## Video

[![{E['video_title']}](https://i.ytimg.com/vi/{YT['en']}/hqdefault.jpg)](https://www.youtube.com/watch?v={YT['en']})

Vietnamese video: [youtube.com/watch?v={YT['vi']}](https://www.youtube.com/watch?v={YT['vi']})

## Guides for couples

{guides}

## Languages

The website is in [English]({WEB}), [Tiếng Việt]({WEB}vi/), [Deutsch]({WEB}de/), [فارسی]({WEB}fa/), [ខ្មែរ]({WEB}km/) and [Čeština]({WEB}cs/). The app itself is in 60+ languages.

## {V['app']}

{V['desc']}

- Tải trên Google Play: [{V['app']}]({PLAY}&hl=vi)
- Tải trên App Store: [{V['ios_name']}]({IOS}?ct=github-readme-vi&mt=8)
- Trang web tiếng Việt: [demngayyeu.pages.dev/vi/]({WEB}vi/)
- Trang giới thiệu: [{BASE}vi/]({BASE}vi/)

## Links

- Google Play: {PLAY}
- App Store: {IOS}
- Website: {WEB}
- Developer on Google Play (FAVAS Group): {DEV}
- YouTube: {YT_CHANNEL}
- Privacy policy: {PRIV}

Formerly called "{E['old_app']}" (Android) and "{V['old_app']}" in Vietnamese.

This repository holds only the promo page; the page is built by `tools/gen.py` from the website's text.
'''


open(os.path.join(ROOT, 'index.html'), 'w').write(page('en', en.T, posts_en.P))
os.makedirs(os.path.join(ROOT, 'vi'), exist_ok=True)
open(os.path.join(ROOT, 'vi', 'index.html'), 'w').write(page('vi', vi.T, posts_vi.P))
open(os.path.join(ROOT, 'README.md'), 'w').write(readme())
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in ('', 'vi/')) + '</urlset>\n')
open(os.path.join(ROOT, '.nojekyll'), 'w').write('')
