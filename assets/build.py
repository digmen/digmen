"""Draws the profile artwork. No third-party widgets: run `python3 assets/build.py` after editing the text below."""
import pathlib, random
from html import escape

OUT = pathlib.Path(__file__).parent
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
THEMES = {
    "dark":  dict(bg="#12161d", line="#2b323d", ink="#f2efe9", mute="#a3abb7", accent="#b140c6", small="#cf74e0", cell="#2a323e", edge="#4a5462"),
    "light": dict(bg="#faf8f5", line="#ddd7ce", ink="#1b1d21", mute="#5b616b", accent="#b140c6", small="#a236b6", cell="#e2dcd2", edge="#b9b1a5"),
}
HERO = {
    "en": ("Software Engineer", ["Browser engine, multiplayer games,", "Telegram platforms, web and mobile products."]),
    "ru": ("Software Engineer", ["Браузерный движок, мультиплеерные игры,", "Telegram-платформы, веб и мобильные продукты."]),
}
HERO_SMALL = {
    "en": ("Software Engineer", ["Browser engine, multiplayer games,", "Telegram platforms, web and mobile."]),
    "ru": ("Software Engineer", ["Браузерный движок, мультиплеерные", "игры, Telegram, веб и мобильное."]),
}
# key: (title, {lang: (two description lines, fact)}, stack)
CARDS = {
    "mental": ("Mental", {
        "en": ("Online prep for ORT, the university entrance", "exam in Kyrgyzstan: practice, mocks, a plan.", "Live at mental.kg"),
        "ru": ("Онлайн-подготовка к ОРТ в Кыргызстане:", "практика, пробники и личный план.", "Работает на mental.kg")}, "Python · FastAPI · React · PostgreSQL"),
    "browser": ("rust-browser", {
        "en": ("A browser engine from scratch: no V8, no Blink.", "Runs JavaScript straight from compressed bytecode.", "40,000+ test262 checks pass"),
        "ru": ("Браузерный движок с нуля: без V8 и Blink.", "Исполняет JavaScript прямо из сжатого байткода.", "40 000+ проверок test262 пройдено")}, "Rust"),
    "vpn": ("VPNForge", {
        "en": ("A bot that turns a bare server into a VPN", "with its own sales bot, fully over SSH.", "40 nodes set up by 28 owners"),
        "ru": ("Бот превращает пустой сервер в VPN", "со своим ботом-продавцом, всё по SSH.", "40 узлов у 28 владельцев")}, "TypeScript · grammY · Linux"),
    "party": ("Watch Party", {
        "en": ("Watch a video in sync with friends: rooms,", "chat, guest access, its own streaming pipeline.", "Live at watch.kerry.zone"),
        "ru": ("Синхронный просмотр видео с друзьями:", "комнаты, чат, вход без аккаунта, своя раздача.", "Работает на watch.kerry.zone")}, "NestJS · Vue · Redis · FFmpeg"),
    "meeland": ("Meeland.io", {
        "en": ("Multiplayer browser game: server and client", "logic, 16 players per room at 20 ticks a second.", "Released on CrazyGames"),
        "ru": ("Мультиплеерная браузерная игра, сервер и", "клиент: 16 игроков в комнате, 20 тиков/с.", "Выпущена на CrazyGames")}, "Colyseus · uWebSockets · PlayCanvas"),
    "teztam": ("TezTam", {
        "en": ("Real-estate marketplace for Kyrgyzstan.", "I work on the mobile app and the backend.", "Live at teztam.com"),
        "ru": ("Доска недвижимости для Кыргызстана.", "Моя часть: мобильное приложение и бэкенд.", "Работает на teztam.com")}, "React Native · NestJS · PostgreSQL"),
    "pngify": ("Pngify", {
        "en": ("Telegram bot: slides, Word, Excel and PDF", "into PNG, converted inside a sandbox.", "Live as @PngifyBot"),
        "ru": ("Telegram-бот: презентации, Word, Excel и PDF", "в PNG, конвертация внутри песочницы.", "Работает как @PngifyBot")}, "TypeScript · grammY · LibreOffice"),
}

def hero(lang, t):
    role, lines = HERO[lang]
    rnd, cells = random.Random(17), []
    # A stream of variable-length instructions with a read head: the idea behind rust-browser.
    for row in range(9):
        x, y = 520, 40 + row * 25
        while x < 800:
            w = min(rnd.choice([12, 12, 20, 28, 44, 60]), 800 - x)
            if w < 8: break
            hot = rnd.random() < .16
            delay = row * .55 + (x - 520) / 280 * .55
            cells.append(f'<rect class="{"h" if hot else "c"}" x="{x}" y="{y}" width="{w}" height="15" rx="3" style="animation-delay:{delay:.2f}s"/>')
            x += w + 6
    body = "".join(f'<text class="m" x="40" y="{196 + i * 27}" font-size="18">{escape(s)}</text>' for i, s in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 290" width="840" height="290" role="img" aria-label="digmen, {role}">
<style>text{{font-family:{SANS}}}.m{{fill:{t["mute"]}}}.c{{fill:{t["cell"]};animation:c 6s infinite}}.h{{fill:{t["accent"]};animation:h 6s infinite}}
@keyframes c{{0%,9%,100%{{fill:{t["cell"]}}}3%{{fill:{t["ink"]}}}}}@keyframes h{{0%,9%,100%{{opacity:.8}}3%{{opacity:1;fill:{t["ink"]}}}}}
@media(prefers-reduced-motion:reduce){{.c,.h{{animation:none}}}}</style>
<rect x=".5" y=".5" width="839" height="289" rx="14" fill="{t["bg"]}" stroke="{t["line"]}"/>
<text x="36" y="104" font-size="76" font-weight="800" letter-spacing="-3" fill="{t["ink"]}">digmen</text>
<text x="40" y="148" font-size="27" font-weight="600" fill="{t["accent"]}">{role}</text>{body}
{"".join(cells)}</svg>'''

def hero_small(lang, t):
    """Phone layout: the same artwork stacked, so the text stays readable at about 360 px."""
    role, lines = HERO_SMALL[lang]
    rnd, cells = random.Random(17), []
    for row in range(4):
        x = 24
        while x < 396:
            w = min(rnd.choice([12, 12, 20, 28, 44, 60]), 396 - x)
            if w < 8: break
            cells.append(f'<rect x="{x}" y="{218 + row * 21}" width="{w}" height="13" rx="3" fill="{t["accent"] if rnd.random() < .16 else t["cell"]}"/>')
            x += w + 6
    body = "".join(f'<text x="24" y="{150 + i * 24}" font-size="17" fill="{t["mute"]}">{escape(s)}</text>' for i, s in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 320" width="420" height="320" role="img" aria-label="digmen, {role}">
<style>text{{font-family:{SANS}}}</style>
<rect x=".5" y=".5" width="419" height="319" rx="14" fill="{t["bg"]}" stroke="{t["line"]}"/>
<text x="21" y="76" font-size="62" font-weight="800" letter-spacing="-2.5" fill="{t["ink"]}">digmen</text>
<text x="24" y="113" font-size="24" font-weight="600" fill="{t["accent"]}">{role}</text>{body}
{"".join(cells)}</svg>'''

def card(key, lang, t):
    title, texts, stack = CARDS[key]
    a, b, fact = texts[lang]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 412 176" width="412" height="176" role="img" aria-label="{escape(title)}: {escape(a)} {escape(b)} {escape(fact)}">
<style>text{{font-family:{SANS}}}</style>
<rect x=".5" y=".5" width="411" height="175" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>
<text x="22" y="42" font-size="21" font-weight="700" fill="{t["ink"]}">{escape(title)}</text>
<text x="22" y="72" font-size="15" fill="{t["mute"]}">{escape(a)}</text>
<text x="22" y="93" font-size="15" fill="{t["mute"]}">{escape(b)}</text>
<text x="22" y="126" font-size="15" font-weight="600" fill="{t["small"]}">{escape(fact)}</text>
<text x="22" y="153" font-size="12.5" style="font-family:{MONO}" fill="{t["mute"]}">{escape(stack)}</text></svg>'''

def mental_wide(lang, t):
    """Full-width card: an exam answer sheet that fills itself in."""
    title, texts, stack = CARDS["mental"]
    a, b, fact = texts[lang]
    rnd, sheet, n = random.Random(5), [], 0
    for col in range(3):
        for row in range(5):
            x0, y, pick = 492 + col * 112, 32 + row * 28, rnd.randrange(4)
            for i in range(4):
                x = x0 + i * 22
                sheet.append(f'<circle cx="{x}" cy="{y}" r="7.5" fill="none" stroke="{t["edge"]}" stroke-width="1.5"/>')
                if i == pick:
                    sheet.append(f'<circle class="f" cx="{x}" cy="{y}" r="7.5" fill="{t["accent"]}" style="animation-delay:{n * .28:.2f}s"/>')
            n += 1
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 176" width="840" height="176" role="img" aria-label="{title}: {escape(a)} {escape(b)} {escape(fact)}">
<style>text{{font-family:{SANS}}}.f{{transform-box:fill-box;transform-origin:center;animation:f 9s infinite backwards}}
@keyframes f{{0%{{transform:scale(0)}}3%{{transform:scale(1.2)}}5%,52%{{transform:scale(1)}}56%,100%{{transform:scale(0)}}}}
@media(prefers-reduced-motion:reduce){{.f{{animation:none}}}}</style>
<rect x=".5" y=".5" width="839" height="175" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>
<text x="22" y="46" font-size="26" font-weight="700" fill="{t["ink"]}">{title}</text>
<text x="22" y="76" font-size="16" fill="{t["mute"]}">{escape(a)}</text>
<text x="22" y="98" font-size="16" fill="{t["mute"]}">{escape(b)}</text>
<text x="22" y="128" font-size="16" font-weight="600" fill="{t["small"]}">{escape(fact)}</text>
<text x="22" y="154" font-size="12.5" style="font-family:{MONO}" fill="{t["mute"]}">{escape(stack)}</text>{"".join(sheet)}</svg>'''

def main():
  for lang in HERO:
    for name, t in THEMES.items():
        (OUT / f"hero-{lang}-{name}.svg").write_text(hero(lang, t), encoding="utf-8")
        (OUT / f"hero-small-{lang}-{name}.svg").write_text(hero_small(lang, t), encoding="utf-8")
        (OUT / f"mental-wide-{lang}-{name}.svg").write_text(mental_wide(lang, t), encoding="utf-8")
        for key in CARDS:
            (OUT / f"{key}-{lang}-{name}.svg").write_text(card(key, lang, t), encoding="utf-8")

if __name__ == "__main__":
    main()
