"""Tic-tac-toe in the README. A visitor opens an issue titled "ttt: 1".."ttt: 9" or "ttt: new", the bot answers.

`play.py` takes every open move, updates the board and leaves replies in replies.json;
`play.py reply` posts them and closes the issues once the board has been pushed.
"""
import json, os, pathlib, random, re, subprocess, sys
from urllib.parse import quote

HERE = pathlib.Path(__file__).parent
ROOT, STATE, REPLIES = HERE.parent, HERE / "state.json", HERE / "replies.json"
REPO = "digmen/digmen"
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
TITLE = re.compile(r"ttt: ([1-9]|new)")
LOGIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")
START = {"board": " " * 9, "score": {"x": 0, "o": 0, "draw": 0}, "last": None}
TEXT = {
    "README.md": dict(
        how="You play X, the bot plays O. Click an empty cell and press Create on the page that opens. The board updates in about half a minute, then refresh.",
        body="Just press Create, the bot will do the rest.", cell="cell {}", new="Start a new game",
        over={"x": "X wins!", "o": "The bot wins this one.", "draw": "It's a draw."},
        score="Visitors {x} · Bot {o} · Draws {draw}", last="last move by"),
    "README.ru.md": dict(
        how="Ты за крестики, бот за нолики. Нажми на пустую клетку и отправь задачу, которая откроется. Поле обновится примерно за полминуты, потом обнови страницу.",
        body="Просто отправь, остальное сделает бот.", cell="клетка {}", new="Начать новую игру",
        over={"x": "Крестики выиграли!", "o": "В этот раз выиграл бот.", "draw": "Ничья."},
        score="Гости {x} · Бот {o} · Ничьи {draw}", last="последний ход:"),
}

def win_line(b):
    return next((l for l in LINES if b[l[0]] != " " and b[l[0]] == b[l[1]] == b[l[2]]), None)

def result(b):
    line = win_line(b)
    return b[line[0]] if line else None if " " in b else "draw"

def put(b, i, mark):
    return b[:i] + mark + b[i + 1:]

def answer(b, rnd=random):
    """Win, block, otherwise anything. It misses forks on purpose, so people can beat it."""
    free = [i for i in range(9) if b[i] == " "]
    for mark in "ox":
        for i in free:
            if win_line(put(b, i, mark)): return i
    return rnd.choice(free)

def move(state, what, login, rnd=random):
    """Applies one move and returns the reply for the issue."""
    b = state["board"]
    if what == "new":
        if not result(b): return "This game is still going, pick an empty cell."
        state["board"] = " " * 9
        return "New board is ready. Your move."
    i = int(what) - 1
    if result(b): return "This game is already over. Start a new one from the profile."
    if b[i] != " ": return "That cell is taken, someone was faster. Refresh the profile and pick another one."
    b, state["last"] = put(b, i, "x"), login
    text = ""
    if not result(b):
        j = answer(b, rnd)
        b, text = put(b, j, "o"), f"The bot took cell {j + 1}. "
    state["board"], end = b, result(b)
    if end: state["score"][end] += 1
    return text + {"x": "You won!", "o": "The bot won this time.", "draw": "It's a draw.", None: "Your move again."}[end]

def render(state, t):
    b, line, end = state["board"], win_line(state["board"]) or (), result(state["board"])
    link = lambda what: f"https://github.com/{REPO}/issues/new?title={quote(f'ttt: {what}')}&body={quote(t['body'])}".replace("&", "&amp;")
    def cell(i):
        name = {" ": "empty"}.get(b[i], b[i]) + ("-win" if i in line else "")
        img = (f'<picture><source media="(prefers-color-scheme: dark)" srcset="game/{name}-dark.svg">'
               f'<img src="game/{name}-light.svg" width="96" alt="{t["cell"].format(i + 1) if b[i] == " " else b[i].upper()}"></picture>')
        return f'<a href="{link(i + 1)}">{img}</a>' if b[i] == " " and not end else img
    rows = "<br>\n".join("\n".join(cell(i) for i in range(r, r + 3)) for r in (0, 3, 6))
    tail = t["score"].format(**state["score"])
    if state["last"]: tail += f' · {t["last"]} <a href="https://github.com/{state["last"]}">{state["last"]}</a>'
    over = f'<p align="center"><b>{t["over"][end]}</b> <a href="{link("new")}">{t["new"]}</a></p>\n\n' if end else ""
    return f'{t["how"]}\n\n<p align="center">\n{rows}\n</p>\n\n{over}<p align="center">{tail}</p>'

def write(state):
    STATE.write_text(json.dumps(state, indent=1) + "\n", encoding="utf-8")
    for name, t in TEXT.items():
        f = ROOT / name
        head, rest = f.read_text(encoding="utf-8").split("<!-- game -->\n")
        tail = rest.split("\n<!-- /game -->", 1)[1]
        f.write_text(f"{head}<!-- game -->\n{render(state, t)}\n<!-- /game -->{tail}", encoding="utf-8")

def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout

def main():
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else START
    replies = []
    if os.environ.get("GH_TOKEN"):
        # All open moves, not only the one that triggered the run: GitHub drops queued runs when several people play at once.
        issues = json.loads(gh("issue", "list", "-R", REPO, "--state", "open", "--search", "ttt in:title", "--limit", "50", "--json", "number,title,author"))
        one = os.environ.get("ISSUE", "")
        if one.isdigit() and all(i["number"] != int(one) for i in issues):
            issues.append(json.loads(gh("issue", "view", one, "-R", REPO, "--json", "number,title,author")))
        for issue in sorted(issues, key=lambda i: i["number"]):
            what, login = TITLE.fullmatch(issue["title"].strip()), issue["author"]["login"]
            if what and LOGIN.fullmatch(login):
                replies.append([issue["number"], move(state, what[1], login)])
    write(state)
    REPLIES.write_text(json.dumps(replies), encoding="utf-8")

def reply():
    for number, text in json.loads(REPLIES.read_text(encoding="utf-8")):
        gh("issue", "close", str(number), "-R", REPO, "--comment", f"{text}\n\nhttps://github.com/digmen")

if __name__ == "__main__":
    reply() if sys.argv[1:] == ["reply"] else main()
