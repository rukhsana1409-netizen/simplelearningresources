"""Generate catalog-driven Free Learning Games directories."""
from __future__ import annotations
import hashlib, json, re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog/games.json"
OUTPUT, HOMEPAGE = ROOT / "games.html", ROOT / "index.html"
ANALYTICS_OUTPUT = ROOT / "game-analytics-catalog.json"
ANALYTICS_WORKER_OUTPUT = ROOT / "cloudflare/download-analytics/src/game-metadata.mjs"
HOME_START, HOME_END = "    <!-- GENERATED HOME GAMES START -->", "    <!-- GENERATED HOME GAMES END -->"
SHELL_START, SHELL_END = "<!-- GENERATED GAME DIRECTORY NAV START -->", "<!-- GENERATED GAME DIRECTORY NAV END -->"

def load_catalog():
    data = json.loads(CATALOG.read_text(encoding="utf-8")); taxonomy = data.get("taxonomy", {})
    grades, subjects, games = taxonomy.get("grades"), taxonomy.get("subjects"), data.get("games")
    if data.get("schemaVersion") != 3 or not all(isinstance(v, list) for v in (grades, subjects, games)):
        raise ValueError("games catalog must use schemaVersion 3 with grades, subjects, and games")
    for records, kind in ((grades, "grade"), (subjects, "subject")):
        ids = []
        for record in records:
            if set(record) != {"id", "label", "description"} or not all(isinstance(v, str) and v for v in record.values()):
                raise ValueError(f"Every {kind} needs id, label, and description")
            ids.append(record["id"])
        if len(ids) != len(set(ids)): raise ValueError(f"Duplicate {kind} id")
    grade_ids, subject_ids = {x["id"] for x in grades}, {x["id"] for x in subjects}
    required = {"id","title","description","ageRange","skills","playHref","previewHref","placements","analytics"}
    seen = set()
    for game in games:
        if set(game) != required or not all(isinstance(game[x], str) and game[x] for x in required - {"placements","analytics"}):
            raise ValueError("Every game must define the complete game contract")
        if game["id"] in seen or game["playHref"] != f'/games/{game["id"]}/': raise ValueError(f'Invalid game id or URL: {game["id"]}')
        pairs = []
        for placement in game["placements"]:
            if set(placement) != {"gradeId","subjectId"}: raise ValueError(f'Invalid placement for {game["id"]}')
            pair = placement["gradeId"], placement["subjectId"]
            if pair[0] not in grade_ids or pair[1] not in subject_ids or pair in pairs: raise ValueError(f'Unknown or duplicate placement for {game["id"]}')
            pairs.append(pair)
        if not pairs: raise ValueError(f'Game {game["id"]} needs a placement')
        analytics = game["analytics"]
        if not {"difficulties","categories"} <= set(analytics) <= {"difficulties","categories","tracksCompletion"}: raise ValueError(f'Invalid analytics for {game["id"]}')
        seen.add(game["id"])
    return grades, subjects, games

def load_games(): return load_catalog()[2]

def build_analytics_payload(games):
    metadata = {}
    for game in games:
        entry = {"title":game["title"],"difficulties":game["analytics"]["difficulties"],"categories":game["analytics"]["categories"]}
        if "tracksCompletion" in game["analytics"]: entry["tracksCompletion"] = game["analytics"]["tracksCompletion"]
        metadata[game["id"]] = entry
    compact = json.dumps(metadata, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return {"version":hashlib.sha256(compact.encode()).hexdigest()[:16],"gameCount":len(metadata),"games":metadata}

def write_analytics_metadata(games):
    payload = build_analytics_payload(games)
    ANALYTICS_OUTPUT.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
    worker = json.dumps(payload["games"],ensure_ascii=False,indent=2)
    ANALYTICS_WORKER_OUTPUT.write_text(f"// Generated from catalog/games.json. Do not edit.\nexport const GAME_METADATA = Object.freeze({worker});\n",encoding="utf-8",newline="\n")

def shell(title, description, path, content, back=None):
    back_nav = "" if back is None else f'<nav class="game-back-nav" aria-label="Game navigation"><a class="game-back-link" href="{escape(back[1],quote=True)}">&larr; Back to {escape(back[0])}</a></nav>'
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="google-adsense-account" content="ca-pub-7543692368591799"><script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7543692368591799" crossorigin="anonymous"></script><link rel="icon" href="/favicon.ico"><link rel="canonical" href="https://simplelearningresources.com{path}"><meta name="description" content="{escape(description,quote=True)}"><link rel="stylesheet" href="/style.css"><script src="/nav.js" defer></script><title>{escape(title)} | Learning Made Simple</title></head><body><nav class="main-nav"><a class="logo" href="/"><img class="logo-mark" src="/site-icon-source.png" alt="" width="34" height="34"><span>Learning Made Simple</span></a><div class="nav-links"><a href="/">Home</a><a href="/games.html">Games</a><a href="/worksheets.html">Resources</a><a href="/preschool.html">By Grade</a><a href="/about.html">About</a><a href="/contact.html">Contact</a></div></nav><main class="library games-directory">{back_nav}{content}</main><footer><div class="footer-content"><div class="footer-brand"><h3>Learning Made Simple</h3><p>Simple resources. Meaningful learning.</p></div><div class="footer-links"><div><h4>Explore</h4><a href="/">Home</a><a href="/worksheets.html">All Resources</a><a href="/games.html">Free Learning Games</a><a href="/about.html">About</a><a href="/contact.html">Contact</a></div><div><h4>Information</h4><a href="/privacy.html">Privacy Policy</a><a href="/terms.html">Terms of Use</a><a href="/disclaimer.html">Disclaimer</a></div></div></div><div class="footer-bottom"><p>&copy; 2026 Learning Made Simple. All rights reserved.</p></div></footer><script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token":"a6fe9e891acb4cffadbe27263f7ec4bd"}}'></script></body></html>'''

def games_for(games, grade, subject=None):
    return [g for g in games if any(p["gradeId"]==grade and (subject is None or p["subjectId"]==subject) for p in g["placements"])]

def game_cards(games):
    return "\n".join(f'''<article class="game-directory-card"><a class="game-directory-preview" href="{escape(g['playHref'],quote=True)}"><img src="{escape(g['previewHref'],quote=True)}" alt="{escape(g['title'],quote=True)} game preview" width="900" height="600" loading="lazy"></a><div class="game-directory-copy"><p class="game-age">{escape(g['ageRange'])}</p><h2>{escape(g['title'])}</h2><p>{escape(g['description'])}</p><a class="game-play-link" href="{escape(g['playHref'],quote=True)}">Play Now</a></div></article>''' for g in games)

def render(grades, games):
    cards = "\n".join(f'''<a class="game-grade-card game-grade-{g['id']}" href="/games/{g['id']}/"><h2>{escape(g['label'])}</h2><p>{escape(g['description'])}</p><span class="game-card-action">Explore games</span></a>''' for g in grades)
    return shell("Free Learning Games","Play free learning games organized by grade and subject.","/games.html",f'<div class="library-header"><h1>Learning Games</h1><p>Choose a grade, then explore games by subject. No sign-in required.</p></div><div class="game-grade-grid">{cards}</div>')

def render_grade(grade, subjects, games):
    populated = [(s,games_for(games,grade["id"],s["id"])) for s in subjects]; populated = [(s,m) for s,m in populated if m]
    cards = "\n".join(f'''<a class="game-subject-card" href="/games/{grade['id']}/{s['id']}/"><h2>{escape(s['label'])}</h2><p>{escape(s['description'])}</p><span class="game-card-action">View games</span></a>''' for s,m in populated)
    return shell(f'{grade["label"]} Games',f'Free learning games for {grade["label"]}.',f'/games/{grade["id"]}/',f'<div class="library-header"><h1>{escape(grade["label"])} Games</h1><p>Choose a subject to find the right kind of practice.</p></div><div class="game-subject-grid">{cards}</div>',("Games","/games.html"))

def render_subject(grade, subject, games):
    return shell(f'{grade["label"]} {subject["label"]}',f'{subject["description"]} Free games for {grade["label"]}.',f'/games/{grade["id"]}/{subject["id"]}/',f'<div class="library-header"><h1>{escape(grade["label"])} {escape(subject["label"])}</h1><p>{escape(subject["description"])}</p></div><div class="game-catalog-grid">{game_cards(games)}</div>',(grade["label"],f'/games/{grade["id"]}/'))

def render_home_cards(games):
    return "\n".join(f'''    <article class="home-game-card">
        <a class="home-game-preview" href="{g['playHref']}" aria-label="Play {escape(g['title'],quote=True)}">
            <img src="{g['previewHref']}" alt="{escape(g['title'],quote=True)} game preview" width="900" height="600" loading="lazy">
        </a>
        <div class="home-game-copy">
            <p class="home-game-grade">{escape(g['ageRange'])}</p>
            <h3>{escape(g['title'])}</h3>
            <a class="home-game-play" href="{g['playHref']}">Play Now</a>
        </div>
    </article>''' for g in games[:4])

def update_homepage(games):
    source = HOMEPAGE.read_text(encoding="utf-8")
    if source.count(HOME_START)!=1 or source.count(HOME_END)!=1: raise ValueError("Homepage needs one games marker pair")
    before,rest=source.split(HOME_START,1); _,after=rest.split(HOME_END,1)
    HOMEPAGE.write_text(f'{before}{HOME_START}\n{render_home_cards(games)}\n{HOME_END}{after}',encoding="utf-8",newline="\n")

def update_game_shells(grades, subjects, games):
    for game in games:
        nav = f'''{SHELL_START}<nav class="game-back-nav game-shell-nav" aria-label="Game navigation"><a class="game-back-link" href="/games.html">&larr; Back to Games</a></nav>{SHELL_END}'''
        path = ROOT / "games" / game["id"] / "index.html"; source = path.read_text(encoding="utf-8")
        if source.count(SHELL_START) == source.count(SHELL_END) == 1:
            source = re.sub(re.escape(SHELL_START) + r".*?" + re.escape(SHELL_END), nav, source, flags=re.DOTALL)
        else:
            source, count = re.subn(r'<a class="game-shell-back"[^>]*>.*?</a>', nav, source, count=1)
            if count != 1: raise ValueError(f'Game shell {game["id"]} needs one directory navigation target')
        path.write_text(source,encoding="utf-8",newline="\n")

def game_directory_paths():
    grades,subjects,games=load_catalog(); paths=["games.html"]
    for grade in grades:
        paths.append(f'games/{grade["id"]}/')
        paths += [f'games/{grade["id"]}/{s["id"]}/' for s in subjects if games_for(games,grade["id"],s["id"])]
    return paths + [g["playHref"].lstrip("/") for g in games]

def generate():
    grades,subjects,games=load_catalog(); OUTPUT.write_text(render(grades,games),encoding="utf-8",newline="\n")
    for grade in grades:
        root=ROOT/"games"/grade["id"]; root.mkdir(parents=True,exist_ok=True); (root/"index.html").write_text(render_grade(grade,subjects,games),encoding="utf-8",newline="\n")
        for subject in subjects:
            matches=games_for(games,grade["id"],subject["id"])
            if matches:
                target=root/subject["id"]; target.mkdir(parents=True,exist_ok=True); (target/"index.html").write_text(render_subject(grade,subject,matches),encoding="utf-8",newline="\n")
    update_homepage(games); update_game_shells(grades,subjects,games); write_analytics_metadata(games); return len(games)

if __name__ == "__main__": print(f"GENERATED games={generate()} path={OUTPUT.relative_to(ROOT)}")
