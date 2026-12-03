#!/usr/bin/env python3
"""Generate the Jumpin Gym static redesign sample from official public copy only."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

stores = json.loads((ROOT / "data/stores.json").read_text(encoding="utf-8"))
gallery = json.loads((ROOT / "data/gallery.json").read_text(encoding="utf-8"))
cards = json.loads((ROOT / "data/cards.json").read_text(encoding="utf-8"))
clippings = json.loads((ROOT / "data/clippings.json").read_text(encoding="utf-8"))

REGIONS = {
    "hki": {"zh": "香港島", "en": "Hong Kong Island"},
    "kln": {"zh": "九龍", "en": "Kowloon"},
    "nt": {"zh": "新界", "en": "New Territories"},
}

LOGO, FAVICON = "assets/logo.png", "assets/favicon.png"
QR = "assets/misc/data_home_jpg-qrcode.jpg"
BANNER = {
    "life4": "assets/banners/home_Banner_4Frame-WebBanner.jpg",
    "newsletter": "assets/banners/home_Banner_NL26V3_TVbanner.jpg",
    "party": "assets/banners/home_Banner_Reservation_Top_Banner.jpg",
    "gift4": "assets/banners/home_Banner_Gift4TicketWinnerNov-Banner.jpg",
    "disney": "assets/banners/home_Banner_TOP_Banner_(DisneyPrincess).jpg",
    "member": "assets/banners/home_banner_TOP_Banner_(RedDot)20250625.jpg",
}
POSTER = {
    "life4": "assets/misc/data_news_4Frame-Poster(S)-Web.jpg",
    "disney": "assets/misc/data_news_Princess_Poster-WEB.jpg",
    "gift4": "assets/gifts/data_news_Gift4TicketWinnerNov-POSTER(Web).jpg",
    "maze": "assets/misc/data_news_20240620Notice.jpg",
    "paykool": "assets/misc/data_news_paykoolJP.jpg",
    "gsa": "assets/awards/data_The-Good-Student-Awards_2026-GSA-ForWeb(FINISHED).jpg",
    "benefit": "assets/member/member-zone_Member_benefit_2026-01-MForm.jpg",
    "benefit2": "assets/member/member-zone_Member_benefit_2025-06-MForm_02_20250821.jpg",
    "vip": "assets/member/member-zone_VIP_information_2026-01-VIP-Poster(WEB)-v2-01.jpg",
    "newsletter": "assets/member/data_news_NL26V3_WebPoster.jpg",
    "party_fee": "assets/party/data_Party_Party_Fee01092026.jpg",
    "reserve": "assets/party/data_Party_Reservation_Poster.jpg",
}
BADGES = [
    ("assets/badges/data_content_link-qmark.png", "Qmark"),
    ("assets/badges/data_content_link-tsb.png", "TSB"),
    ("assets/badges/data_content_link-gc.png", "GC"),
    ("assets/badges/data_content_link-pround.png", "Pround"),
    ("assets/badges/data_content_link-heart.png", "Heart"),
    ("assets/badges/data_content_link-caring-02.png", "Caring"),
]
GIFTS = [f"assets/gifts/member-zone_Gift_2026Vol3-Gift{i}.jpg" for i in range(1, 9)]
GAMES = [
    {"img": "assets/games/data_home_Ride-Photo-09-20260106.jpg",
     "zh": ("彈跳迷宮", "分店地址見分店一覽（設有「彈跳迷宮」標示的分店）。"),
     "en": ("Maze", "See the branch list for stores marked with Maze.")},
    {"img": "assets/games/data_home_Rainbow-Photo-a-compressor.jpg",
     "zh": ("主題彩虹攤位", "分店：荷里活廣場、太古城中心、西九龍中心"),
     "en": ("Co-Brand Rainbow", "Branches: Plaza Hollywood、City Plaza、Dragon Centre")},
    {"img": "assets/games/data_home_Prize-Machine-Photo-a-compressor.jpg",
     "zh": ("合作禮品機", "分店：黃埔花園、西九龍中心、荷里活廣場、太古城中心"),
     "en": ("Co-Brand Prize Machine", "Branches: Whampoa Garden Treasure World、Dragon Centre、Winsor House、City Plaza、Plaza Hollywood")},
    {"img": "assets/games/data_home_Ride-Photo-04-20260106.jpg",
     "zh": ("卡通搖擺車", "分店：黃埔花園。身高要求：80CM 或以上"),
     "en": ("Cartoon Swing Train", "Branches: Whampoa Garden Treasure World. Height requirement: 80CM or above")},
    {"img": "assets/games/data_home_Ride-Photo-05-20260106.jpg",
     "zh": ("海盜船", "分店：黃埔花園。身高要求：80CM 或以上。140CM以下小童需由成人陪同乘坐"),
     "en": ("Mini Rocking Tug", "Branches: Whampoa Garden Treasure World. Height requirement: 80CM or above. Children under 140cm must be accompanied by an adult")},
    {"img": "assets/games/data_home_Ride-Photo-02-20260106.jpg",
     "zh": ("碰碰車", "分店：黃埔花園、葵芳新都會廣場。身高要求"),
     "en": ("Pumber Car", "Branches: Whampoa Garden Treasure World, Metroplaza. Height requirement")},
    {"img": "assets/games/data_home_Ride-Photo-07-20260106.jpg",
     "zh": ("彈跳飛車", "分店：黃埔花園。身高要求：80CM 或以上。140CM以下小童須由成人陪同乘坐"),
     "en": ("Jump Around", "Branches: Whampoa Garden. Height requirement: 80CM or above. Children under 140cm must be accompanied by an adult")},
    {"img": "assets/games/data_home_Ride-Photo-10-20260106.jpg",
     "zh": ("瘋狂跑車手", "分店：黃埔花園、翩滙坊、大埔富善。身高要求：80-120CM"),
     "en": ("Kids Motorcar", "Branches: Whampoa Garden Treasure World, Tai Po Fu Shin, Papillons Square. Height requirement: 80-120CM")},
]
OUT = {
    "booking": "https://www.jumpingym.com/party/booking-birthdayparty",
    "enquiries": "https://www.jumpingym.com/partyenquiries",
    "contact": "https://register.jumpingym.com/contactus",
    "app": "https://www.jumpingym.com/downloadapp/",
    "awards_form": "https://www.jumpingym.com/the-good-student-awards/2026gsadownload",
    "memberregulation": "https://www.jumpingym.com/memberregulation",
    "foundation": "https://register.jumpingym.com/foundation/aboutus.aspx",
    "facebook": "https://www.facebook.com/JumpinGymU.S.A",
    "youtube": "https://www.youtube.com/user/jpg0609/featured",
    "official": "https://www.jumpingym.com/",
    "gsa_party": "https://www.jumpingym.com/the-good-student-awards/gsa2026party",
    "gsa_prizes": "https://www.jumpingym.com/the-good-student-awards/gsa2026prizelist",
    "gifts": "https://www.jumpingym.com/202110-202202-gift",
}
FONTS = "https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&family=Sora:wght@600;700;800&display=swap"

UI = {
    "zh": dict(sample="此為重新設計樣本，只供內部檢視，並非正式已上線的 jumpingym.com。",
               skip="跳到主要內容", hotline="顧客服務熱線", lang_zh="中文", lang_en="English",
               brand="美國冒險樂園", home="首頁", find="搵分店", party="籌辦派對", life4="人生四格",
               benefit="會員優惠", news="最新消息", about="關於我們", awards="好學生獎勵計劃",
               gallery="相簿", clippings="傳媒報導", recruit="加入我們", terms="服務條款",
               contact="聯絡我們", card="會員卡資料", newsletter="會員通訊", vip="VIP 資訊",
               corp="公司派對", school="學校派對", menu="開啟選單", facebook="Facebook",
               youtube="YouTube", foundation="兒童基金", footer_visit="遊玩", footer_news="最新",
               footer_company="公司", copyright="Copyright © Jumpin Gym U.S.A. Ltd. All Rights Reserved.",
               browse_hint="建議使用 Firefox、Chrome 瀏覽器。", app="冒險樂園手機程式", more="了解更多"),
    "en": dict(sample="This is an internal redesign sample, not the live jumpingym.com site.",
               skip="Skip to main content", hotline="Customer service hotline", lang_zh="中文", lang_en="English",
               brand="Jumpin Gym U.S.A.", home="Home", find="Find a store", party="Plan a party",
               life4="Life 4 Cuts", benefit="Member Benefit", news="News", about="About Us",
               awards="The Good Student Awards", gallery="Gallery", clippings="Newspaper Clipping",
               recruit="Recruit", terms="Terms of Service", contact="Contact Us", card="Membership Card",
               newsletter="Newsletter", vip="VIP information", corp="Corporate Party", school="School Party",
               menu="Open menu", facebook="Facebook", youtube="YouTube", foundation="CHILDREN FOUNDATION",
               footer_visit="Visit", footer_news="Latest", footer_company="Company",
               copyright="Copyright © Jumpin Gym U.S.A. Ltd. All Rights Reserved.",
               browse_hint="Best viewed in Firefox or Chrome.", app="Jumpingym APP", more="Learn more"),
}


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def rel(depth: int, path: str) -> str:
    if path.startswith(("http://", "https://", "tel:", "mailto:", "#")):
        return path
    return ("../" * depth) + path.lstrip("/")


def tighten(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = re.sub(r"(?<=[\u4e00-\u9fff]) (?=[\u4e00-\u9fff，。、！？：；,.])", "", text)
    text = re.sub(r"(?<=[，。、！？：；]) (?=[\u4e00-\u9fff])", "", text)
    text = re.sub("[ \t]+\n", "\n", text)
    return re.sub("\n{3,}", "\n\n", text).strip()


def load_official(lang: str, name: str) -> str:
    folder = ROOT / "data/official" / lang
    p = folder / name
    if not p.exists():
        found = list(folder.glob(name + "*"))
        if not found:
            return ""
        p = found[0]
    raw = p.read_text(encoding="utf-8")
    if "===TEXT===" in raw:
        raw = raw.split("===TEXT===", 1)[1]
    raw = re.sub(r"^FILE:.*\n", "", raw)
    raw = re.sub(r"^TITLE:.*\n", "", raw)
    raw = re.sub(r"^HEADINGS:.*\n", "", raw)
    raw = tighten(raw)
    raw = raw.replace("[email protected]", "promo@jumpingym.com")
    raw = raw.replace("[email protected]", "promo@jumpingym.com")
    return raw


def strip_crumbs(text: str, titles) -> str:
    nav_labels = {
        "首頁", "Home", "Toggle navigation", "Copyright © Jumpin Gym", "U.S.A.",
        "Ltd. All Rights Reserved.", "服務條款", "關於我們", "加入我們", "聯絡我們", "|", "\u200b",
        "最新消息", "News", "會員專區", "Member Zone", "大派對", "Party", "照相館", "Gallery",
        "分店", "Branches", "好學生", "The Good Student Awards", "會員優惠", "Member Benefit",
        "VIP 資訊", "VIP information", "會員卡資料", "Membership Card", "會員通訊", "Newsletter",
        "禮品推介", "Gifts", "兒童月刊", "Monthly Magazine", "最新開放預訂日期", "Latest Reservation Opening Date",
        "冒險樂園 生日大派對", "冒險樂園生日大派對", "Jumpin Gym Birthday Party",
        "冒險樂園 生日派對分店", "冒險樂園生日派對分店", "Jumpin Gym Birthday Party Branches",
        "代訂到會", "Catering Service", "公司派對", "Corporate Party", "學校派對", "School Party",
        "星級派對評分", "Rate Your Party", "好學生得獎名單", "The Good Student Awards Prize List",
        "第30屆冒險樂園好學生獎勵計劃頒獎大派對",
        "The 30th Jumpin Gym U.S.A. Good Student Awards Programme Party",
        "第30屆好學生獎勵計劃", "The 30th Good Student Awards",
        "中學組、小學組及幼稚園報名表格 (下載)",
        "Application Form for Secondary, Primary Schools and Kindergartens (Download)",
        "生日派對", "Birthday Party", "烘焙教室", "Bakery", "活動", "Activities",
        "傳媒報導", "Newspaper Clipping", "香港島", "Hong Kong Island", "九龍區", "九龍", "Kowloon",
        "新界區", "新界", "New Territories",
        "彈跳迷宮告示", "Maze Notice", "迪士尼公主入會/續會推廣",
        "Disney PRINCESS membership recruitment/renewal", "Disney PRINCESS membership recruitment", "Disney PRINCESS入會/續會推廣", "Disney PRINCESS入會/續會推廣",
        "玩票有禮．代幣激賞雙週", "玩票有『禮』", "Gift for Ticket Winner",
        "PayKool信用卡聯乘推廣", "PayKool credit card joint promotion",
        "人生四格 遊戲卡", "人生四格遊戲卡", "Life 4 Cuts Game Card",
        "條款及細則", "Terms and Conditions", "Terms and conditions", "terms and conditions",
        "好學生獎勵計劃", "按此下", "載", "Click here",
    }
    drop = set(nav_labels) | set(titles)
    lines = [ln.strip() for ln in text.splitlines()]
    out = []
    started = False
    for ln in lines:
        if ln == "" or ln.startswith("建議使用"):
            if started:
                out.append(ln)
            continue
        if ln in drop:
            continue
        # concatenated leftover nav
        nav_hits = sum(1 for x in nav_labels if x and len(x) >= 6 and x in ln)
        if nav_hits >= 3 and not ln.startswith("*") and not re.match(r"^\d+", ln) and len(ln) < 280:
            continue
        started = True
        out.append(ln)
    while out and (out[-1] in drop or out[-1].startswith("建議使用") or out[-1] == "|" or out[-1] == ""):
        out.pop()
    return "\n".join(out).strip()


def paras(text: str) -> str:
    if not text.strip():
        return ""
    chunks = re.split(r"\n\s*\n", text.strip())
    htmls = []
    for ch in chunks:
        ch = ch.strip()
        if not ch:
            continue
        lines = [ln for ln in ch.split("\n") if ln.strip()]
        numbered = sum(1 for ln in lines if re.match(r"^\d+[\.\)]\s*", ln))
        if numbered >= 3:
            items, buf = [], []
            for ln in lines:
                if re.match(r"^\d+[\.\)]\s*", ln):
                    if buf:
                        items.append(" ".join(buf))
                    buf = [re.sub(r"^\d+[\.\)]\s*", "", ln)]
                else:
                    buf.append(ln)
            if buf:
                items.append(" ".join(buf))
            htmls.append("<ol>" + "".join(f"<li>{esc(it)}</li>" for it in items) + "</ol>")
        else:
            htmls.append("<p>" + "<br>\n".join(esc(ln) for ln in lines) + "</p>")
    return "\n".join(htmls)


def out_link(href: str, label: str, cls: str = "btn btn-out") -> str:
    return f'<a class="{cls}" href="{esc(href)}" target="_blank" rel="noopener noreferrer">{esc(label)}</a>'


def img(depth: int, src: str, alt: str) -> str:
    if not src:
        return ""
    return f'<img src="{rel(depth, src)}" alt="{esc(alt)}">'


def pair(lang: str, zh_path: str):
    zh_depth = 0 if zh_path in ("",) else zh_path.count("/")
    if lang == "zh":
        return zh_depth, ("../" * zh_depth) + "en/" + zh_path
    depth = zh_depth + 1
    alt = ("../" * depth) + zh_path
    if zh_path == "":
        alt = "../"
    return depth, alt


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def nav_link(u, depth, key, path, active, cls=""):
    is_act = " is-active" if active == key else ""
    return f'<a class="{cls}{is_act}" href="{rel(depth, path)}">{esc(u[key])}</a>'


def page_shell(lang, depth, title, content, active="", description="", alt_href="", extra_head=""):
    u = UI[lang]
    h = lambda p: rel(depth, p)
    if lang == "zh":
        lang_html = f'<span class="is-active">{esc(u["lang_zh"])}</span><a href="{esc(alt_href)}" lang="en">{esc(u["lang_en"])}</a>'
    else:
        lang_html = f'<a href="{esc(alt_href)}" lang="zh-HK">{esc(u["lang_zh"])}</a><span class="is-active">{esc(u["lang_en"])}</span>'
    news_sub = (
        '<div class="has-sub">' + nav_link(u, depth, "news", "news/", active) +
        '<div class="sub">' +
        nav_link(u, depth, "news", "news/", active) +
        nav_link(u, depth, "awards", "awards/", active) +
        nav_link(u, depth, "gallery", "gallery/", active) +
        nav_link(u, depth, "clippings", "clippings/", active) +
        "</div></div>"
    )
    nav = (
        '<nav class="primary-nav" aria-label="Primary">'
        + nav_link(u, depth, "find", "branches/", active, "nav-cta")
        + nav_link(u, depth, "party", "party/birthdayparty/", active)
        + nav_link(u, depth, "life4", "life4cuts2026/", active)
        + nav_link(u, depth, "benefit", "member-zone/member-benefit/", active)
        + news_sub
        + nav_link(u, depth, "about", "about/", active)
        + "</nav>"
    )
    mobile = (
        '<nav id="mobile-nav" class="mobile-nav">'
        + nav_link(u, depth, "find", "branches/", active)
        + nav_link(u, depth, "party", "party/birthdayparty/", active)
        + nav_link(u, depth, "life4", "life4cuts2026/", active)
        + nav_link(u, depth, "benefit", "member-zone/member-benefit/", active)
        + '<div class="sub-links">'
        + nav_link(u, depth, "news", "news/", active)
        + nav_link(u, depth, "awards", "awards/", active)
        + nav_link(u, depth, "gallery", "gallery/", active)
        + nav_link(u, depth, "clippings", "clippings/", active)
        + "</div>"
        + nav_link(u, depth, "about", "about/", active)
        + nav_link(u, depth, "contact", "contact/", active)
        + nav_link(u, depth, "recruit", "recruit/", active)
        + "</nav>"
    )
    social = (
        '<div class="social">'
        + out_link(OUT["facebook"], u["facebook"], "")
        + out_link(OUT["youtube"], u["youtube"], "")
        + "</div>"
    )
    badges = "".join(f'<img src="{h(src)}" alt="{esc(alt)}">' for src, alt in BADGES)
    meta = f'<meta name="description" content="{esc(description)}">' if description else ""
    full_title = f"{title}｜{u['brand']}" if title != u["brand"] else title
    html_lang = "zh-HK" if lang == "zh" else "en"
    colon = "：" if lang == "zh" else ": "
    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
{meta}
<link rel="icon" href="{h(FAVICON)}" type="image/png">
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{h("css/styles.css")}">
{extra_head}
</head>
<body data-root="{esc(h(""))}">
<a class="skip" href="#main">{esc(u["skip"])}</a>
<div class="sample-banner">{esc(u["sample"])} {out_link(OUT["official"], "jumpingym.com", "")}</div>
<div class="topbar"><div class="topbar-inner">
  <div class="hotline">{esc(u["hotline"])}{colon}<a href="tel:+85226407900">2640 7900</a></div>
  <div class="lang">{lang_html}</div>
</div></div>
<header class="site-header">
  <div class="header-inner">
    <a class="logo" href="{h("")}"><img src="{h(LOGO)}" alt="{esc(u["brand"])}"></a>
    {nav}
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="{esc(u["menu"])}"><span></span><span></span><span></span></button>
  </div>
  {mobile}
</header>
<main id="main">{content}</main>
<footer class="site-footer"><div class="footer-inner">
  <div class="footer-grid">
    <div>
      <a class="logo" href="{h("")}"><img src="{h(LOGO)}" alt="{esc(u["brand"])}" style="background:#fff;border-radius:0.6rem;padding:0.35rem 0.45rem"></a>
      <p>{esc(u["hotline"])}{colon}<a href="tel:+85226407900">2640 7900</a></p>
      {social}
      <p>{out_link(OUT["foundation"], u["foundation"], "")}</p>
    </div>
    <div><h2>{esc(u["footer_visit"])}</h2><ul>
      <li><a href="{h("branches/")}">{esc(u["find"])}</a></li>
      <li><a href="{h("party/birthdayparty/")}">{esc(u["party"])}</a></li>
      <li><a href="{h("member-zone/member-benefit/")}">{esc(u["benefit"])}</a></li>
      <li><a href="{h("member-zone/membership-card/")}">{esc(u["card"])}</a></li>
      <li><a href="{h("member-zone/newsletter/")}">{esc(u["newsletter"])}</a></li>
    </ul></div>
    <div><h2>{esc(u["footer_news"])}</h2><ul>
      <li><a href="{h("life4cuts2026/")}">{esc(u["life4"])}</a></li>
      <li><a href="{h("news/")}">{esc(u["news"])}</a></li>
      <li><a href="{h("awards/")}">{esc(u["awards"])}</a></li>
      <li><a href="{h("gallery/")}">{esc(u["gallery"])}</a></li>
      <li><a href="{h("clippings/")}">{esc(u["clippings"])}</a></li>
    </ul></div>
    <div><h2>{esc(u["footer_company"])}</h2><ul>
      <li><a href="{h("about/")}">{esc(u["about"])}</a></li>
      <li><a href="{h("recruit/")}">{esc(u["recruit"])}</a></li>
      <li><a href="{h("contact/")}">{esc(u["contact"])}</a></li>
      <li><a href="{h("terms/")}">{esc(u["terms"])}</a></li>
    </ul></div>
  </div>
  <div class="badges">{badges}</div>
  <div class="legal">
    <p>{esc(u["copyright"])}</p>
    <p>{esc(u["browse_hint"])}</p>
    <p>{esc(u["sample"])}</p>
  </div>
</div></footer>
<script src="{h("js/main.js")}"></script>
</body></html>
"""


def crumbs(lang, depth, items):
    bits = []
    for label, path in items:
        bits.append(f'<a href="{rel(depth, path)}">{esc(label)}</a>' if path is not None else f"<span>{esc(label)}</span>")
    return f'<nav class="crumbs" aria-label="breadcrumb">{" / ".join(bits)}</nav>'


def page_hero(lang, depth, kicker, title, lead, trail):
    lead_html = f"<p>{esc(lead)}</p>" if lead else ""
    return f"""<section class="page-hero"><div class="wrap">
    {crumbs(lang, depth, trail)}
    <p class="kicker">{esc(kicker)}</p>
    <h1>{esc(title)}</h1>
    {lead_html}
    </div></section>"""


HOME_ZH_LEAD = "美國冒險樂園分店遍佈全港，您可暢玩最新大型機動遊戲及各項經典玩意、更有過千款禮品以供換領，也可舉辦生日派對！"
HOME_EN_LEAD = "Since June.1994, Jumpin Gym is a Hong Kong chain-style indoor amusement park company. There are over 50 Jumpin Gym branches throughout in Hong Kong. The company has a leading position in the Hong Kong indoor amusement park business."
LIFE4_EN_DATES = "The event period is from 26 October, 2026 to 24 January, 2027. The final deadline for the prize redemption is 27 January, 2027."
LIFE4_ZH_DATES = "活動日期由2026年10月26日起至2027年1月24日，最後領獎至2027年1月27日。"


def home(lang, depth):
    u = UI[lang]
    lead = HOME_ZH_LEAD if lang == "zh" else HOME_EN_LEAD
    h1 = "歡迎來到美國冒險樂園" if lang == "zh" else "Welcome to Jumping Gym USA"
    kicker = "Jumpin Gym U.S.A." if lang == "zh" else "美國冒險樂園"
    campaign = "人生四格遊戲卡" if lang == "zh" else "Life 4 Cuts Game Card"
    campaign_sub = LIFE4_ZH_DATES if lang == "zh" else LIFE4_EN_DATES
    tasks = [
        ("01", "find", "branches/",
         "用地區、店名、電話或設施搜尋。每間分店有獨立頁，地址、電話同營業時間均以文字顯示。" if lang == "zh"
         else "Search by area, name, phone or facilities. Each store has its own page with address, telephone and opening hours in text.",
         "前往分店地址" if lang == "zh" else "Open the store finder"),
        ("02", "party", "party/birthdayparty/",
         "生日派對簡介及官方守則。預訂、查詢同付款請使用官網現有系統，本樣本不設收款。" if lang == "zh"
         else "Birthday party introduction and official rules. Reservations and payment stay on the official systems; this sample does not take bookings.",
         "睇派對簡介" if lang == "zh" else "Read the party guide"),
        ("03", "benefit", "member-zone/member-benefit/",
         "公開會員優惠說明。本樣本沒有登入或入會系統。" if lang == "zh"
         else "Public member-benefit information. This sample has no login or membership signup.",
         "睇會員優惠" if lang == "zh" else "Read member benefits"),
    ]
    task_html = "".join(
        f'<a class="task" href="{rel(depth, path)}"><span class="num">{n}</span><h3>{esc(u[key])}</h3><p>{esc(desc)}</p><span class="go">{esc(go)} \u2192</span></a>'
        for n, key, path, desc, go in tasks
    )
    games_html = "".join(
        f'<article class="game">{img(depth, g["img"], g[lang][0])}<div class="body"><h3>{esc(g[lang][0])}</h3><p>{esc(g[lang][1])}</p></div></article>'
        for g in GAMES
    )
    news = [
        (POSTER["vip"], "member-zone/vip/", u["vip"]),
        (BANNER["life4"], "life4cuts2026/", "人生四格 遊戲卡" if lang == "zh" else "Life 4 Cuts Game Card"),
        (BANNER["disney"], "news/disneyprincess2026/", "迪士尼公主入會/續會推廣" if lang == "zh" else "Disney PRINCESS membership recruitment/renewal"),
        (BANNER["gift4"], "news/gift4-ticket-winner/", "玩票有禮．代幣激賞雙週" if lang == "zh" else "Gift for Ticket Winner"),
        (BANNER["newsletter"], "member-zone/newsletter/", "會員通訊" if lang == "zh" else "Newsletter"),
        (BANNER["party"], "party/birthdayparty/", "冒險樂園 生日大派對" if lang == "zh" else "Jumpin Gym Birthday Party"),
        (BANNER["member"], "member-zone/member-benefit/", "會員優惠" if lang == "zh" else "Member Benefit"),
    ]
    news_html = "".join(
        f'<a class="card" href="{rel(depth, path)}">{img(depth, banner, title)}<div class="body"><h3>{esc(title)}</h3></div></a>'
        for banner, path, title in news
    )
    gifts_html = "".join(img(depth, g, "禮品圖片" if lang == "zh" else "Gift image") for g in GIFTS)
    gift_note = ("以下為官方主頁展示的禮品圖片（2026年第3期相關展示），官網未附獨立產品說明文字。"
                 if lang == "zh" else
                 "Gift images as shown on the official homepage (2026 Vol.3 display). The official site does not publish separate product captions.")
    app_label = ("按下或掃描 QR Code（前往官網下載頁）" if lang == "zh" else "Click or scan the QR Code (official download page)")
    want = "今日想做咩？" if lang == "zh" else "What would you like to do?"
    start = "先揀行程" if lang == "zh" else "Start here"
    featured = "官方現正公布" if lang == "zh" else "Currently featured"
    attractions_k = "場內玩意" if lang == "zh" else "Attractions"
    attractions_h = "大型機動遊戲及經典攤位" if lang == "zh" else "Rides and classic games"
    attr_note = ("玩樂資料按官網主頁原文列出；「碰碰車」身高要求於官網未有寫上具體高度。"
                 if lang == "zh" else
                 "Attraction details follow the official homepage wording. The bumper car listing on the official site does not state a specific height figure.")
    gifts_k = "禮品推介" if lang == "zh" else "Gifts"
    gifts_h = "禮品圖片" if lang == "zh" else "Gift pictures"
    gift_btn = "官網禮品推介" if lang == "zh" else "Official gift page"
    dl = "前往下載頁" if lang == "zh" else "Go to the download page"
    return f"""
<section class="hero"><div class="hero-grid">
  <div>
    <p class="eyebrow">{esc(kicker)}</p>
    <h1>{esc(h1)}</h1>
    <p class="lead">{esc(lead)}</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="{rel(depth, "branches/")}">{esc(u["find"])}</a>
      <a class="btn btn-navy" href="{rel(depth, "party/birthdayparty/")}">{esc(u["party"])}</a>
      <a class="btn btn-ghost" href="{rel(depth, "life4cuts2026/")}">{esc(campaign)}</a>
    </div>
  </div>
  <figure class="hero-card">
    <a href="{rel(depth, "life4cuts2026/")}">{img(depth, BANNER["life4"], campaign)}</a>
    <figcaption><strong>{esc(campaign)}</strong><span>{esc(campaign_sub)}</span></figcaption>
  </figure>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><div><p class="kicker">{esc(want)}</p><h2 class="mt-0">{esc(start)}</h2></div></div>
  <div class="tasks">{task_html}</div>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="section-head"><div><p class="kicker">{esc(u["news"])}</p><h2 class="mt-0">{esc(featured)}</h2></div>
    <a href="{rel(depth, "news/")}">{esc(u["more"])}</a></div>
  <div class="cards cols-3">{news_html}</div>
</div></section>
<section class="section" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><div class="wrap">
  <div class="section-head"><div><p class="kicker">{esc(attractions_k)}</p><h2 class="mt-0">{esc(attractions_h)}</h2></div></div>
  <div class="game-grid">{games_html}</div>
  <p class="muted" style="margin-top:1rem">{esc(attr_note)}</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><div><p class="kicker">{esc(gifts_k)}</p><h2 class="mt-0">{esc(gifts_h)}</h2></div>
    {out_link(OUT["gifts"], gift_btn)}</div>
  <p class="muted">{esc(gift_note)}</p>
  <div class="gift-grid">{gifts_html}</div>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap">
  <div class="out-box">
    <h2>{esc(u["app"])}</h2>
    <p>{esc(app_label)}</p>
    <div class="btn-row">{out_link(OUT["app"], dl, "btn btn-light")}{img(depth, QR, "QR Code eng")}</div>
  </div>
</div></section>
"""


def branches_page(lang, depth):
    u = UI[lang]
    title = "分店地址" if lang == "zh" else "Branches"
    lead = ("用地區、店名、電話或設施搜尋。每間分店均有獨立頁面，地址、電話及營業時間以文字顯示。"
            if lang == "zh" else
            "Search by area, name, telephone or facilities. Every store has its own page with address, telephone and opening hours in text.")
    hero = page_hero(lang, depth, u["find"], title, lead, [(u["home"], ""), (title, None)])
    all_lab, search, area, fac, ph = (
        ("全部", "搜尋", "地區", "設施", "店名、地址或電話") if lang == "zh"
        else ("All", "Search", "Area", "Facilities", "Name, address or phone")
    )
    maze, party = ("彈跳迷宮", "派對") if lang == "zh" else ("Maze", "Party")
    return hero + f"""
<section class="section"><div class="wrap">
  <form class="finder-bar" role="search" onsubmit="return false">
    <label class="field">{esc(search)}
      <input id="store-search" type="search" placeholder="{esc(ph)}" autocomplete="off">
    </label>
    <div>
      <div class="muted" style="font-weight:700;font-size:0.85rem;margin-bottom:0.3rem">{esc(area)}</div>
      <div class="chips">
        <button type="button" class="chip is-on" data-region="all" aria-pressed="true">{esc(all_lab)}</button>
        <button type="button" class="chip" data-region="hki" aria-pressed="false">{esc(REGIONS["hki"][lang])}</button>
        <button type="button" class="chip" data-region="kln" aria-pressed="false">{esc(REGIONS["kln"][lang])}</button>
        <button type="button" class="chip" data-region="nt" aria-pressed="false">{esc(REGIONS["nt"][lang])}</button>
      </div>
    </div>
    <div>
      <div class="muted" style="font-weight:700;font-size:0.85rem;margin-bottom:0.3rem">{esc(fac)}</div>
      <div class="chips">
        <button type="button" class="chip" data-fac="maze" aria-pressed="false">{esc(maze)}</button>
        <button type="button" class="chip" data-fac="party" aria-pressed="false">{esc(party)}</button>
      </div>
    </div>
  </form>
  <p class="result-count" id="result-count"></p>
  <div id="store-results" class="store-list"></div>
</div></section>
<script src="{rel(depth, "js/stores.js")}"></script>
<script src="{rel(depth, "js/branches.js")}"></script>
"""


def hours_table(store, lang):
    rows = store["hours"][lang] or store["hours"]["zh"]
    raw = store["hours_raw"][lang] or store["hours_raw"]["zh"]
    if not rows:
        return f"<p>{esc(raw)}</p>"
    parts = "".join(
        f"<div><span>{esc(h['days'])}</span><span>{esc(h['open'])}\u2013{esc(h['close'])}</span></div>"
        for h in rows
    )
    return f'<div class="hours">{parts}</div><p class="muted" style="font-size:0.85rem;margin-top:0.6rem">{esc(raw)}</p>'


def jsonld_store(store, lang):
    name = f"{'美國冒險樂園' if lang == 'zh' else 'Jumpin Gym U.S.A.'} {store['name'][lang]}"
    data = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": name,
        "image": "https://www.jumpingym.com/image/data/content/logo.png",
        "telephone": store["phone_tel"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": store["address"][lang],
            "addressCountry": "HK",
            "addressRegion": REGIONS[store["region"]][lang],
        },
    }
    if store.get("geo"):
        data["geo"] = {"@type": "GeoCoordinates", "latitude": store["geo"]["lat"], "longitude": store["geo"]["lng"]}
    if store["hours"][lang]:
        data["openingHours"] = [f"{h['days']} {h['open']}-{h['close']}" for h in store["hours"][lang]]
    return json.dumps(data, ensure_ascii=False, indent=2)


def store_page(store, lang, depth):
    u = UI[lang]
    name = store["name"][lang]
    region = REGIONS[store["region"]][lang]
    labels = {"maze": "彈跳迷宮" if lang == "zh" else "Maze", "party": "派對" if lang == "zh" else "Party"}
    facs = "".join(f'<span class="fac">{esc(labels[f])}</span>' for f in store.get("facilities") or [])
    fac_html = f'<div class="fac-pills">{facs}</div>' if facs else ""
    map_link = out_link(store["map_url"], "在 Google 地圖開啟" if lang == "zh" else "Open in Google Maps", "btn btn-ghost") if store.get("map_url") else ""
    hero = page_hero(lang, depth, region, name, store["address"][lang],
                     [(u["home"], ""), ("分店地址" if lang == "zh" else "Branches", "branches/"), (name, None)])
    details, hours, loc, back, mapnote = (
        ("到店資料", "營業時間", "位置", "返回分店一覽",
         "地圖圖片取自官網公開分店頁。開啟 Google 地圖時使用分店座標，並無使用官網的地圖 API 金鑰。")
        if lang == "zh" else
        ("Store details", "Opening hours", "Location", "Back to all stores",
         "The map image is from the official public store listing. The Google Maps link uses the published coordinates and does not use the official site's map API key.")
    )
    addr, tel_l, area_l = ("地址", "電話", "地區") if lang == "zh" else ("Address", "Tel", "Area")
    return hero + f"""
<section class="section"><div class="wrap store-layout">
  <div class="panel">
    <h2>{esc(details)}</h2>
    <dl class="nap">
      <dt>{esc(addr)}</dt><dd>{esc(store["address"][lang])}</dd>
      <dt>{esc(tel_l)}</dt><dd><a class="tel" href="tel:{esc(store["phone_tel"])}">{esc(store["phone_display"])}</a></dd>
      <dt>{esc(area_l)}</dt><dd>{esc(region)}</dd>
    </dl>
    {fac_html}
    <h2 style="margin-top:1.2rem">{esc(hours)}</h2>
    {hours_table(store, lang)}
    <div class="btn-row"><a class="btn btn-primary" href="{rel(depth, "branches/")}">{esc(back)}</a></div>
  </div>
  <div class="panel">
    <h2>{esc(loc)}</h2>
    <figure class="map-fig">{img(depth, store.get("map_image_local") or "", name)}</figure>
    <div class="btn-row">{map_link}</div>
    <p class="muted" style="font-size:0.85rem">{esc(mapnote)}</p>
  </div>
</div></section>
<script type="application/ld+json">
{jsonld_store(store, lang)}
</script>
"""


def official_article(lang, depth, title, official_file, kicker, trail, poster=None, extra=""):
    u = UI[lang]
    raw = load_official(lang, official_file)
    body = strip_crumbs(raw, [title, kicker, "最新消息", "News", "條款及細則", "Terms and Conditions",
                              "Terms and conditions", "terms and conditions", "Terms", "好學生", "會員專區",
                              "Member Zone", "大派對", "Party"])
    empty = "官網此頁主要以海報公布，沒有額外正文。" if lang == "zh" else "The official page is published mainly as a poster, with no extra body text."
    hero = page_hero(lang, depth, kicker, title, "", trail)
    poster_html = f'<figure class="poster">{img(depth, poster, title)}</figure>' if poster else ""
    return hero + f"""
<section class="section"><div class="wrap">
  {poster_html}
  <article class="prose">{paras(body) if body else "<p class='muted'>" + esc(empty) + "</p>"}{extra}</article>
</div></section>
"""


def party_page(lang, depth):
    u = UI[lang]
    title = "冒險樂園 生日大派對" if lang == "zh" else "Jumpin Gym Birthday Party"
    raw = load_official(lang, "party_birthdayparty.txt")
    body = strip_crumbs(raw, [title, "大派對", "Party", "條款及細則", "預訂及參加派對守則:", "預訂及參加派對守則"])
    hero = page_hero(lang, depth, u["party"], title, "",
                     [(u["home"], ""), (title, None)])
    party_stores = [s for s in stores if "party" in (s.get("facilities") or [])]
    store_links = "".join(
        f'<li><a href="{rel(depth, "store/" + s["slug"] + "/")}">{esc(s["name"][lang])}</a></li>'
        for s in party_stores
    )
    out_box = f"""
    <div class="out-box">
      <h2>{"預訂與查詢" if lang == "zh" else "Reservations and enquiries"}</h2>
      <p>{"本頁只提供派對簡介及官方守則。預訂、查詢及付款請使用官網現有系統，本樣本不設收款或訂場。" if lang == "zh" else "This page is an introduction with the official rules only. Reservations, enquiries and payment stay on the official systems. This sample does not take bookings or payments."}</p>
      <div class="btn-row">
        {out_link(OUT["booking"], "最新開放預訂日期" if lang == "zh" else "Latest Reservation Opening Date", "btn btn-light")}
        {out_link(OUT["enquiries"], "派對查詢" if lang == "zh" else "Party enquiries", "btn btn-light")}
      </div>
    </div>
    <div class="panel" style="margin-top:1rem">
      <h2>{"官網標示設有派對設施的分店" if lang == "zh" else "Stores marked with party facilities on the official branch list"}</h2>
      <ul>{store_links}</ul>
      <p class="muted">{"亦可參考" if lang == "zh" else "See also"}
        <a href="{rel(depth, "party/corporate-party/")}">{esc(u["corp"])}</a>、
        <a href="{rel(depth, "party/school-party/")}">{esc(u["school"])}</a>。
      </p>
    </div>
    """
    return hero + f"""
<section class="section"><div class="wrap">
  <figure class="poster">{img(depth, POSTER["party_fee"], title)}</figure>
  {out_box}
  <article class="prose" style="margin-top:1.2rem">{paras(body)}</article>
</div></section>
"""


def member_benefit(lang, depth):
    u = UI[lang]
    title = "會員優惠" if lang == "zh" else "Member Benefit"
    raw = load_official(lang, "member-zone_member-benefit.txt")
    body = strip_crumbs(raw, [title, "會員專區", "Member Zone"])
    body = body.replace("[email protected]", "promo@jumpingym.com")
    hero = page_hero(lang, depth, u["benefit"], title, "", [(u["home"], ""), (title, None)])
    extra = f"""
    <div class="btn-row">
      {out_link(OUT["app"], "Jumpin Gym USA iPhone & Android App (Download)", "btn btn-primary")}
      <a class="btn btn-ghost" href="{rel(depth, "member-zone/membership-card/")}">{esc(u["card"])}</a>
      <a class="btn btn-ghost" href="{rel(depth, "member-zone/newsletter/")}">{esc(u["newsletter"])}</a>
      <a class="btn btn-ghost" href="{rel(depth, "member-zone/vip/")}">{esc(u["vip"])}</a>
    </div>
    <p>{"如有任何合作，請電郵至：" if "如有任何合作" in body or lang == "zh" else "For cooperation, please email: "}
      <a href="mailto:promo@jumpingym.com">promo@jumpingym.com</a></p>
    """
    # Avoid duplicating the email paragraph awkwardly: show posters + official text + links
    return hero + f"""
<section class="section"><div class="wrap">
  <figure class="poster">{img(depth, POSTER["benefit"], title)}</figure>
  <figure class="poster">{img(depth, POSTER["benefit2"], title)}</figure>
  <article class="prose">{paras(body)}{extra}</article>
</div></section>
"""


def contact_page(lang, depth):
    u = UI[lang]
    title = "聯絡我們" if lang == "zh" else "Contact Us"
    hero = page_hero(lang, depth, title, title, "", [(u["home"], ""), (title, None)])
    if lang == "zh":
        body = """
        <p>官網聯絡表格設於外部系統。本樣本不內嵌表格，請從下方連出去官網表格，或致電顧客服務熱線。</p>
        <p>顧客服務熱線：<a href="tel:+85226407900">2640 7900</a></p>
        <p>此熱線亦刊於官方活動條款及招聘頁。</p>
        """
        btn = "前往官網聯絡表格"
    else:
        body = """
        <p>The official contact form is hosted on an external system. This sample does not embed the form. Please use the official form link below, or call the customer service hotline.</p>
        <p>Customer service hotline: <a href="tel:+85226407900">2640 7900</a></p>
        <p>This hotline is also published on official promotion terms and the recruit page.</p>
        """
        btn = "Official contact form"
    return hero + f"""
<section class="section"><div class="wrap">
  <article class="prose">{body}
    <div class="btn-row">{out_link(OUT["contact"], btn, "btn btn-primary")}</div>
  </article>
</div></section>
"""


def news_index(lang, depth):
    u = UI[lang]
    title = "最新消息" if lang == "zh" else "News"
    items = [
        ("life4cuts2026/", BANNER["life4"], "人生四格 遊戲卡" if lang == "zh" else "Life 4 Cuts Game Card"),
        ("news/disneyprincess2026/", BANNER["disney"], "迪士尼公主入會/續會推廣" if lang == "zh" else "Disney PRINCESS membership recruitment/renewal"),
        ("news/gift4-ticket-winner/", BANNER["gift4"], "玩票有禮．代幣激賞雙週" if lang == "zh" else "Gift for Ticket Winner"),
        ("news/paykool/", POSTER["paykool"], "PayKool信用卡聯乘推廣" if lang == "zh" else "PayKool credit card joint promotion"),
        ("news/maze-notice/", POSTER["maze"], "彈跳迷宮告示" if lang == "zh" else "Maze Notice"),
        ("awards/", POSTER["gsa"], "第30屆好學生獎勵計劃" if lang == "zh" else "The 30th Good Student Awards"),
        ("member-zone/newsletter/", BANNER["newsletter"], "會員通訊" if lang == "zh" else "Newsletter"),
    ]
    cards_html = "".join(
        f'<a class="card" href="{rel(depth, path)}">{img(depth, banner, t)}<div class="body"><h3>{esc(t)}</h3></div></a>'
        for path, banner, t in items
    )
    hero = page_hero(lang, depth, title, title, "", [(u["home"], ""), (title, None)])
    return hero + f'<section class="section"><div class="wrap"><div class="cards cols-3">{cards_html}</div></div></section>'


def gallery_page(lang, depth):
    u = UI[lang]
    title = "相簿" if lang == "zh" else "Gallery"
    cats = [
        ("birthday", "生日派對" if lang == "zh" else "Birthday Party"),
        ("bakery", "烘焙教室" if lang == "zh" else "Bakery"),
        ("activities", "活動" if lang == "zh" else "Activities"),
    ]
    blocks = []
    for key, label in cats:
        figs = "".join(
            f"<figure>{img(depth, it['local'], it.get('alt') or label)}<figcaption>{esc(it.get('alt') or label)}</figcaption></figure>"
            for it in gallery if it["category"] == key
        )
        blocks.append(f"<h2>{esc(label)}</h2><div class='masonry'>{figs}</div>")
    hero = page_hero(lang, depth, title, title, "", [(u["home"], ""), (title, None)])
    return hero + f"<section class='section'><div class='wrap'>{''.join(blocks)}</div></section>"


def clippings_page(lang, depth):
    u = UI[lang]
    title = "傳媒報導" if lang == "zh" else "Newspaper Clipping"
    items = []
    for c in clippings:
        t = c["title"][lang] or c["title"]["zh"]
        ex = c["excerpt"][lang] or c["excerpt"]["zh"]
        pic = img(depth, c["image"], t) if c.get("image") else ""
        items.append(
            f'<article class="card">{pic}<div class="body"><p class="meta">{esc(c.get("date") or "")}</p><h3>{esc(t)}</h3><p>{esc(ex)}</p></div></article>'
        )
    hero = page_hero(lang, depth, title, title, "", [(u["home"], ""), (title, None)])
    return hero + f'<section class="section"><div class="wrap"><div class="cards cols-2">{"".join(items)}</div></div></section>'


def membership_card_page(lang, depth):
    u = UI[lang]
    title = "會員卡資料" if lang == "zh" else "Membership Card"
    raw = load_official(lang, "member-zone_membership-card.txt")
    body = strip_crumbs(raw, [title, "會員專區", "Member Zone"])
    # Drop the long card-name run from the prose; show cards visually instead
    # Keep intro + how-to sections if present
    keep = []
    for para in re.split(r"\n\s*\n", body):
        if "怎樣使用" in para or "使用電子" in para or "How to" in para or "smart" in para.lower() or "智能會員卡" in para or "Members" in para or "自助提幣" in para or "電子代幣" in para or "insert" in para.lower() or "password" in para.lower() or "token" in para.lower():
            keep.append(para)
        elif lang == "zh" and "會員凡使用" in para:
            keep.append(para)
        elif lang == "en" and ("membership card" in para.lower() or "e-token" in para.lower() or "smart card" in para.lower()):
            keep.append(para)
    figs = "".join(
        f"<figure>{img(depth, c['local'], c.get('label') or c.get('alt') or title)}<figcaption>{esc(re.sub(r'\\s+', ' ', c.get('label') or c.get('alt') or ''))}</figcaption></figure>"
        for c in cards
    )
    hero = page_hero(lang, depth, u["card"], title, "", [(u["home"], ""), (u["benefit"], "member-zone/member-benefit/"), (title, None)])
    return hero + f"""
<section class="section"><div class="wrap">
  <article class="prose">{paras("\\n\\n".join(keep) if keep else body)}</article>
  <h2 style="margin:1.4rem 0 0.8rem">{esc(title)}</h2>
  <div class="gift-grid">{figs}</div>
</div></section>
"""


def awards_page(lang, depth):
    u = UI[lang]
    title = "第30屆好學生獎勵計劃" if lang == "zh" else "The 30th Good Student Awards"
    raw = load_official(lang, "the-good-student-awards_gsa2026.txt")
    body = strip_crumbs(raw, [title, "好學生", "好學生獎勵計劃", "The Good Student Awards", "條款及細則", "Terms and Conditions"])
    extra = f"""
    <div class="btn-row">
      {out_link(OUT["awards_form"], "中學組、小學組及幼稚園報名表格 (下載)" if lang == "zh" else "Application Form for Secondary, Primary Schools and Kindergartens (Download)", "btn btn-primary")}
      {out_link(OUT["gsa_prizes"], "好學生得獎名單" if lang == "zh" else "The Good Student Awards Prize List", "btn btn-ghost")}
      {out_link(OUT["gsa_party"], "第30屆冒險樂園好學生獎勵計劃頒獎大派對" if lang == "zh" else "The 30th Jumpin Gym U.S.A. Good Student Awards Programme Party", "btn btn-ghost")}
    </div>
    """
    return official_article(lang, depth, title, "the-good-student-awards_gsa2026.txt", u["awards"],
                            [(u["home"], ""), (u["awards"], None)], POSTER["gsa"], extra)


def simple_official(lang, depth, title, file, kicker, trail, poster=None, extra=""):
    return official_article(lang, depth, title, file, kicker, trail, poster, extra)


def emit(lang: str):
    u = UI[lang]
    pages = []

    def add(zh_path, title, content, active, desc=""):
        depth, alt = pair(lang, zh_path)
        html_out = page_shell(lang, depth, title, content, active, desc, alt)
        dest = ROOT / ("en/" + zh_path if lang == "en" else zh_path) / "index.html"
        if zh_path == "":
            dest = (ROOT / "en/index.html") if lang == "en" else (ROOT / "index.html")
        write(dest, html_out)
        pages.append(str(dest.relative_to(ROOT)))

    desc_home = HOME_ZH_LEAD if lang == "zh" else HOME_EN_LEAD
    add("", "歡迎來到美國冒險樂園" if lang == "zh" else "Welcome to Jumping Gym USA",
        home(lang, 0 if lang == "zh" else 1), "home", desc_home)

    d_br = 1 if lang == "zh" else 2
    add("branches/", "分店地址" if lang == "zh" else "Branches", branches_page(lang, d_br), "find")

    for s in stores:
        d_st = 2 if lang == "zh" else 3
        add(f"store/{s['slug']}/", s["name"][lang], store_page(s, lang, d_st), "find")

    d2 = 2 if lang == "zh" else 3
    d1 = 1 if lang == "zh" else 2
    add("life4cuts2026/", "人生四格 遊戲卡" if lang == "zh" else "Life 4 Cuts Game Card",
        official_article(lang, d1, "人生四格 遊戲卡" if lang == "zh" else "Life 4 Cuts Game Card",
                         "life4cuts2026.txt", u["life4"],
                         [(u["home"], ""), (u["news"], "news/"), ("人生四格 遊戲卡" if lang == "zh" else "Life 4 Cuts Game Card", None)],
                         POSTER["life4"]), "life4")
    add("party/birthdayparty/", "冒險樂園 生日大派對" if lang == "zh" else "Jumpin Gym Birthday Party",
        party_page(lang, d2), "party")
    add("party/corporate-party/", u["corp"],
        official_article(lang, d2, u["corp"], "party_corporate-party.txt", u["party"],
                         [(u["home"], ""), (u["party"], "party/birthdayparty/"), (u["corp"], None)])
        + f'<section class="section" style="padding-top:0"><div class="wrap">{out_link(OUT["enquiries"], "派對查詢" if lang=="zh" else "Party enquiries")}</div></section>',
        "party")
    add("party/school-party/", u["school"],
        official_article(lang, d2, u["school"], "party_school-party.txt", u["party"],
                         [(u["home"], ""), (u["party"], "party/birthdayparty/"), (u["school"], None)])
        + f'<section class="section" style="padding-top:0"><div class="wrap">{out_link(OUT["enquiries"], "派對查詢" if lang=="zh" else "Party enquiries")}</div></section>',
        "party")
    add("member-zone/member-benefit/", "會員優惠" if lang == "zh" else "Member Benefit",
        member_benefit(lang, d2), "benefit")
    add("member-zone/membership-card/", u["card"], membership_card_page(lang, d2), "benefit")
    add("member-zone/newsletter/", u["newsletter"],
        official_article(lang, d2, u["newsletter"], "member-zone_newsletter.txt", u["benefit"],
                         [(u["home"], ""), (u["benefit"], "member-zone/member-benefit/"), (u["newsletter"], None)],
                         POSTER["newsletter"]), "benefit")
    add("member-zone/vip/", u["vip"],
        official_article(lang, d2, u["vip"], "member-zone_VIPinformation.txt" if lang == "zh" else "member-zone_member-benefit.txt",
                         u["benefit"],
                         [(u["home"], ""), (u["benefit"], "member-zone/member-benefit/"), (u["vip"], None)],
                         POSTER["vip"]), "benefit")
    add("about/", u["about"],
        official_article(lang, d1, u["about"], "about-us.html.txt", u["about"],
                         [(u["home"], ""), (u["about"], None)]), "about")
    add("news/", u["news"], news_index(lang, d1), "news")
    add("news/disneyprincess2026/", "迪士尼公主入會/續會推廣" if lang == "zh" else "Disney PRINCESS membership recruitment/renewal",
        official_article(lang, d2,
                         "迪士尼公主入會/續會推廣" if lang == "zh" else "Disney PRINCESS membership recruitment/renewal",
                         "news_disneyprincess2026.txt", u["news"],
                         [(u["home"], ""), (u["news"], "news/"),
                          ("迪士尼公主入會/續會推廣" if lang == "zh" else "Disney PRINCESS membership recruitment/renewal", None)],
                         POSTER["disney"]), "news")
    add("news/gift4-ticket-winner/", "玩票有禮．代幣激賞雙週" if lang == "zh" else "Gift for Ticket Winner",
        official_article(lang, d2,
                         "玩票有禮．代幣激賞雙週" if lang == "zh" else "Gift for Ticket Winner",
                         "news_Gift4TicketWinnerNov.txt", u["news"],
                         [(u["home"], ""), (u["news"], "news/"),
                          ("玩票有禮．代幣激賞雙週" if lang == "zh" else "Gift for Ticket Winner", None)],
                         POSTER["gift4"]), "news")
    add("news/maze-notice/", "彈跳迷宮告示" if lang == "zh" else "Maze Notice",
        official_article(lang, d2, "彈跳迷宮告示" if lang == "zh" else "Maze Notice",
                         "news_mazenotice.txt", u["news"],
                         [(u["home"], ""), (u["news"], "news/"),
                          ("彈跳迷宮告示" if lang == "zh" else "Maze Notice", None)],
                         POSTER["maze"]), "news")
    add("news/paykool/", "PayKool信用卡聯乘推廣" if lang == "zh" else "PayKool credit card joint promotion",
        official_article(lang, d2, "PayKool信用卡聯乘推廣" if lang == "zh" else "PayKool credit card joint promotion",
                         "news_paykoolJP.txt", u["news"],
                         [(u["home"], ""), (u["news"], "news/"),
                          ("PayKool信用卡聯乘推廣" if lang == "zh" else "PayKool credit card joint promotion", None)],
                         POSTER["paykool"]), "news")
    add("awards/", u["awards"], awards_page(lang, d1), "awards")
    add("gallery/", u["gallery"], gallery_page(lang, d1), "gallery")
    add("clippings/", u["clippings"], clippings_page(lang, d1), "clippings")
    add("terms/", "條款及細則" if lang == "zh" else "Terms of Service",
        official_article(lang, d1, "條款及細則" if lang == "zh" else "Terms of Service",
                         "terms-of-service.html.txt", u["terms"],
                         [(u["home"], ""), (u["terms"], None)]), "terms")
    add("recruit/", u["recruit"],
        official_article(lang, d1, u["recruit"], "recruit.html.txt", u["recruit"],
                         [(u["home"], ""), (u["recruit"], None)],
                         extra=f'<p>{"全職申請請電郵至" if lang=="zh" else "For full-time applications, email"} <a href="mailto:recruit@jumpingym.com">recruit@jumpingym.com</a> {"或致電" if lang=="zh" else "or call"} <a href="tel:+85226407900">2640 7900</a>。</p>'),
        "recruit")
    add("contact/", u["contact"], contact_page(lang, d1), "contact")
    return pages


def write_stores_js():
    payload = json.dumps(stores, ensure_ascii=False)
    write(ROOT / "js/stores.js", "window.JG_STORES = " + payload + ";\n")


def main():
    write_stores_js()
    zh = emit("zh")
    en = emit("en")
    print(f"Wrote {len(zh)} Chinese pages and {len(en)} English pages")


if __name__ == "__main__":
    main()
