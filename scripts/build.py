#!/usr/bin/env python3
"""Holt Köln-Daten von OpenLigaDB und baut index.html aus template.html.
Aufruf: python3 -I build.py <ordner> [json]   (Saison wird automatisch bestimmt)"""
import json, sys, urllib.request, datetime, os
D = sys.argv[1]
TEAM = 65  # 1. FC Köln
now = datetime.datetime.now(datetime.timezone.utc)
season = now.year if now.month >= 7 else now.year - 1
_c = {}
def get(p):
    if p not in _c:
        import time
        for i in range(3):
            try:
                with urllib.request.urlopen("https://api.openligadb.de/" + p, timeout=30) as r:
                    _c[p] = json.load(r)
                break
            except Exception:
                if i == 2: raise
                time.sleep(3 + 4 * i)
    return _c[p]
ok, games, tabs = {}, [], {}
def res(m):
    r = sorted(m.get("matchResults") or [], key=lambda x: x["resultOrderID"])
    if not r: return None
    fin = r[-1]; ht = next((x for x in r if x["resultTypeID"] == 1), None)
    zus = {"AfterExtraTime": "n. V.", "AfterPenalty": "i. E."}.get(fin.get("resultTypeKind"), "")
    if not zus and "Elfmeter" in (fin.get("resultName") or ""): zus = "i. E."
    if not zus and "Verl" in (fin.get("resultName") or ""): zus = "n. V."
    return [fin["pointsTeam1"], fin["pointsTeam2"], [ht["pointsTeam1"], ht["pointsTeam2"]] if ht else None, zus]
for lg, name in (("bl1", "Bundesliga"), ("bl2", "2. Bundesliga"), ("dfb", "DFB-Pokal")):
    try:
        ms = get(f"getmatchdata/{lg}/{season}")
        ok[lg] = True
        for m in ms:
            if TEAM not in (m["team1"]["teamId"], m["team2"]["teamId"]): continue
            tore = [[g.get("matchMinute"), g.get("goalGetterName") or "", g.get("scoreTeam1"), g.get("scoreTeam2"),
                     bool(g.get("isPenalty")), bool(g.get("isOwnGoal"))] for g in (m.get("goals") or [])]
            games.append({"wb": name, "r": m["group"]["groupName"], "t": m["matchDateTimeUTC"],
                          "h": m["team1"]["teamName"], "a": m["team2"]["teamName"],
                          "hk": m["team1"]["teamId"] == TEAM, "fin": bool(m["matchIsFinished"]),
                          "e": res(m), "tore": tore})
    except Exception as ex:
        ok[lg] = False; print("FEHLER", lg, ex)
    if lg != "dfb":
        try:
            t = get(f"getbltable/{lg}/{season}")
            tabs[lg] = [[i + 1, r["teamName"], r["shortName"], r["matches"], r["won"], r["draw"], r["lost"],
                         r["goals"], r["opponentGoals"], r["points"], r["teamInfoId"] == TEAM] for i, r in enumerate(t)]
            ok[lg + "tab"] = True
        except Exception as ex:
            ok[lg + "tab"] = False; print("FEHLER Tabelle", lg, ex)
games.sort(key=lambda g: g["t"])
# ---- Fussball allgemein ----
import re
FB = [("bl1", "Bundesliga", True), ("bl2", "2. Bundesliga", True), ("dfb", "DFB-Pokal", False),
      ("ucl", "Champions League", True), ("uel2026", "Europa League", True), ("DFBN", "DFB-Team", False)]
fb = []
for lg, name, hastab in FB:
    c = {"k": lg, "n": name, "ok": False}
    try:
        ms = get(f"getmatchdata/{lg}/{season}")
        teams, rounds, mm, gids = [], [], [], []
        def ti(n):
            n = n.strip()
            if n not in teams: teams.append(n)
            return teams.index(n)
        for m in sorted(ms, key=lambda x: (x["group"]["groupOrderID"], x["matchDateTimeUTC"] or "")):
            rn = re.sub(r"(\d+)\.(\S)", r"\1. \2", m["group"]["groupName"].strip())
            if rn not in rounds: rounds.append(rn); gids.append(m["group"]["groupOrderID"])
            e = res(m)
            if not e and m.get("goals"):
                gl = m["goals"][-1]; e = [gl["scoreTeam1"], gl["scoreTeam2"], None, ""]
            mm.append([rounds.index(rn), m["matchDateTimeUTC"], ti(m["team1"]["teamName"]), ti(m["team2"]["teamName"]),
                       e[0] if e else None, e[1] if e else None, bool(m["matchIsFinished"]), e[3] if e else ""])
        c.update(ok=len(mm) > 0, r=rounds, g=gids, t=teams, m=mm, s=season)
        if hastab:
            try:
                t = get(f"getbltable/{lg}/{season}")
                c["tab"] = [[i + 1, r["teamName"].strip(), r["shortName"], r["matches"], r["won"], r["draw"], r["lost"],
                             r["goals"], r["opponentGoals"], r["points"], r["teamInfoId"] == TEAM] for i, r in enumerate(t)]
            except Exception as ex:
                print("FEHLER Tabelle", lg, ex)
    except Exception as ex:
        print("FEHLER", lg, ex)
    fb.append(c)
# ---- Motorsport ----
def jget(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)
SESS = {"FirstPractice": "1. Training", "SecondPractice": "2. Training", "ThirdPractice": "3. Training",
        "SprintQualifying": "Sprint-Qualifying", "SprintShootout": "Sprint-Qualifying", "Sprint": "Sprint", "Qualifying": "Qualifying"}
def f1season(y):
    J = "https://api.jolpi.ca/ergast/f1/"
    races = jget(f"{J}{y}.json?limit=100")["MRData"]["RaceTable"]["Races"]
    if not races: return None
    win = {r["round"]: r["Results"][0] for r in jget(f"{J}{y}/results/1.json?limit=100")["MRData"]["RaceTable"]["Races"]}
    out = []
    for r in races:
        ses = [[SESS[k], v["date"] + "T" + v.get("time", "00:00:00Z")] for k, v in r.items() if k in SESS]
        ses.append(["Rennen", r["date"] + "T" + r.get("time", "00:00:00Z")])
        ses.sort(key=lambda x: x[1])
        w = win.get(r["round"])
        out.append({"n": "GP " + de(r["raceName"].replace(" Grand Prix", "")), "o": r["Circuit"]["Location"]["locality"] + ", " + r["Circuit"]["Location"]["country"],
                    "c": r["Circuit"]["circuitName"], "t": ses[-1][1], "s": ses,
                    "w": (w["Driver"]["givenName"] + " " + w["Driver"]["familyName"] + " (" + w["Constructor"]["name"] + ")") if w else None})
    st = {}
    try:
        L = jget(f"{J}{y}/driverstandings.json?limit=50")["MRData"]["StandingsTable"]["StandingsLists"]
        st["fa"] = [[int(d["position"]) if d.get("position") else i+1, d["Driver"]["givenName"] + " " + d["Driver"]["familyName"],
                     (d["Constructors"][-1]["name"] if d["Constructors"] else ""), float(d["points"]), int(d["wins"])] for i, d in enumerate(L[0]["DriverStandings"])] if L else []
        L = jget(f"{J}{y}/constructorstandings.json?limit=50")["MRData"]["StandingsTable"]["StandingsLists"]
        st["te"] = [[int(d["position"]) if d.get("position") else i+1, d["Constructor"]["name"], "", float(d["points"]), int(d["wins"])] for i, d in enumerate(L[0]["ConstructorStandings"])] if L else []
    except Exception as ex:
        print("FEHLER F1 Wertung", ex)
    return {"y": y, "races": out, **st}
DE = {"Australian":"Australien","Chinese":"China","Japanese":"Japan","Bahrain":"Bahrain","Saudi Arabian":"Saudi-Arabien","Miami":"Miami",
      "Canadian":"Kanada","Monaco":"Monaco","Spanish":"Spanien","Barcelona-Catalunya":"Barcelona","Austrian":"Österreich","British":"Großbritannien",
      "Belgian":"Belgien","Hungarian":"Ungarn","Dutch":"Niederlande","Italian":"Italien","Madrid":"Madrid","Azerbaijan":"Aserbaidschan",
      "Singapore":"Singapur","United States":"USA","Mexico City":"Mexiko","São Paulo":"Brasilien","Brazilian":"Brasilien","Las Vegas":"Las Vegas","Qatar":"Katar",
      "Abu Dhabi":"Abu Dhabi","Emilia Romagna":"Emilia-Romagna","Portuguese":"Portugal",
      "Thailand":"Thailand","Brazil":"Brasilien","Argentina":"Argentinien","The United States":"USA","Spain":"Spanien","France":"Frankreich",
      "Italy":"Italien","Catalonia":"Katalonien","The Netherlands":"Niederlande","Germany":"Deutschland","Czechia":"Tschechien",
      "Great Britain":"Großbritannien","Austria":"Österreich","San Marino And The Rimini Riviera":"San Marino","Aragon":"Aragón",
      "Portugal":"Portugal","Japan":"Japan","Malaysia":"Malaysia","Indonesia":"Indonesien","Australia":"Australien","Valencia":"Valencia","Hungary":"Ungarn","Balaton":"Ungarn"}
def de(n): return DE.get(n.strip(), n.strip())
ms = {}
try:
    a = f1season(now.year); b = f1season(now.year + 1)
    ms["f1"] = {"ok": bool(a or b), "akt": b or a, "alt": a if b else None}
except Exception as ex:
    ms["f1"] = {"ok": False}; print("FEHLER F1", ex)
try:
    M = "https://api.motogp.pulselive.com/motogp/"
    seasons = jget(M + "v1/results/seasons")
    def mgcal(y):
        ev = jget(f"{M}v1/events?seasonYear={y}")
        return [{"n": "GP " + de(e["name"].strip().title().replace("Grand Prix Of ", "")), "o": (e.get("circuit") or {}).get("name", ""),
                 "l": e.get("country") or "", "t": e["date_start"], "e": e["date_end"], "st": e.get("status")} for e in ev if e.get("kind") == "GP"]
    cal = mgcal(now.year + 1) or []
    if not cal or all(x["st"] == "NOT-STARTED" for x in cal):
        alt = mgcal(now.year)
    else: alt = []
    if not cal: cal, alt = mgcal(now.year), []
    # WM-Stand: Saison mit Ergebnissen (aktuelles Jahr)
    sid = next(x["id"] for x in seasons if x["year"] == now.year)
    cats = jget(f"{M}v1/results/categories?seasonUuid={sid}")
    cid = next(c["id"] for c in cats if c["name"].startswith("MotoGP"))
    st = jget(f"{M}v2/results/world-standings?season={sid}&category={cid}&type=rider")["classification"]["rider"]
    fa = [[r["position"], r["rider"]["full_name"], r.get("team_name") or "", r["points"], r.get("race_wins", 0)] for r in st if r.get("position")]
    ms["mgp"] = {"ok": bool(cal), "cal": cal, "calY": now.year + 1 if cal and cal[0]["t"][:4] > str(now.year) else now.year, "fa": fa, "faY": now.year}
except Exception as ex:
    ms["mgp"] = {"ok": False}; print("FEHLER MotoGP", ex)
ms["dtm"] = {"ok": False}  # keine dauerhaft kostenlose Quelle bekannt
# ---- Darts (OpenLigaDB, Community-gepflegt) ----
def compdata(lg, yr):
    ms_ = get(f"getmatchdata/{lg}/{yr}")
    teams, rounds, mm = [], [], []
    def ti(n):
        n = (n or "").strip()
        if n not in teams: teams.append(n)
        return teams.index(n)
    for m in sorted(ms_, key=lambda x: (x["matchDateTimeUTC"] or "", x["group"]["groupOrderID"])):
        rn = re.sub(r"(\d+)\.(\S)", r"\1. \2", m["group"]["groupName"].strip())
        if rn not in rounds: rounds.append(rn)
        e = res(m)
        mm.append([rounds.index(rn), m["matchDateTimeUTC"], ti(m["team1"]["teamName"]), ti(m["team2"]["teamName"]),
                   e[0] if e else None, e[1] if e else None, bool(m["matchIsFinished"]), ""])
    return rounds, teams, mm
dt = {"ok": False, "tu": []}
try:
    seen = set()
    for l in get("getavailableleagues"):
        n = l["leagueName"].replace("\u00ad", "").strip(); sc = l["leagueShortcut"]
        try: yr = int(l["leagueSeason"])
        except Exception: continue
        if not ((sc.upper().startswith("PDC") or "darts" in n.lower()) and yr >= now.year - 1): continue
        try:
            r_, t_, m_ = compdata(sc, yr)
        except Exception as ex:
            print("FEHLER Darts", sc, ex); continue
        if not m_: continue
        key = m_[0][1][:10]
        old = next((x for x in dt["tu"] if x["a"][:10] == key), None)
        if old is not None:
            if len(old["m"]) >= len(m_): continue
            dt["tu"].remove(old)
        last = m_[-1]; win = None
        if last[6] and last[4] is not None and last[4] != last[5]:
            win = t_[last[2]] if last[4] > last[5] else t_[last[3]]
        nm = re.sub(r"\s*20\d\d$", "", n)
        if "WM" in nm.upper() and "PDC" not in nm: nm = "PDC " + nm
        if "WM" in nm.upper() and m_[0][1][5:7] == "12": nm = "PDC Darts-WM " + m_[0][1][:4] + "/" + str(int(m_[0][1][:4]) + 1)[2:]
        END = {"PDCDWM2027": "2027-01-03T21:00:00Z"}  # offizielles Ende (OpenLigaDB traegt Runden nach und nach ein)
        dt["tu"].append({"k": sc + str(yr), "sc": sc, "yr": yr, "n": nm, "bOff": END.get(sc + str(yr)), "a": m_[0][1], "b": m_[-1][1], "w": win, "r": r_, "t": t_, "m": m_})
    # nur die letzten 12 Monate + Laufendes/Kommendes
    dt["tu"] = sorted(dt["tu"], key=lambda x: x["a"])
    dt["ok"] = bool(dt["tu"])
except Exception as ex:
    print("FEHLER Darts", ex)
data = {"stand": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "saison": f"{season}/{str(season+1)[2:]}",
        "ok": ok, "spiele": games, "tab": tabs, "fb": fb, "ms": ms, "dt": dt}
if len(sys.argv) > 2 and sys.argv[2] == "json":
    os.makedirs(os.path.join(D, "data"), exist_ok=True)
    open(os.path.join(D, "data", "base.json"), "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    print("ok", ok, "base.json"); sys.exit(0)
js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
html = open(os.path.join(D, "template.html"), encoding="utf-8").read().replace("/*DATEN*/null", js)
open(os.path.join(D, "index.html"), "w", encoding="utf-8").write(html)
print("ok", ok, len(games), "Spiele,", len(html), "Bytes")
