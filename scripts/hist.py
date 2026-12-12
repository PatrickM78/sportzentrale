#!/usr/bin/env python3
"""Historien-Daten (Köln, F1, MotoGP). Abgeschlossene Jahre werden in cache/ gespeichert und nie neu geladen.
Aufruf: python3 -I hist.py <ordner> [koeln|f1|mgp|all]"""
import json, sys, os, time, urllib.request, datetime, re
D = sys.argv[1]; WHAT = sys.argv[2] if len(sys.argv) > 2 else "all"
C = os.path.join(D, "cache"); OUT = os.path.join(D, "data")
now = datetime.datetime.now(datetime.timezone.utc)
def jget(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Sportzentrale/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r: return json.load(r)
        except Exception as ex:
            if i == tries - 1: raise
            time.sleep(3 + 5 * i)
def cached(key, fn):
    p = os.path.join(C, key + ".json")
    if os.path.exists(p): return json.load(open(p, encoding="utf-8"))
    v = fn(); json.dump(v, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); return v
def save(name, v):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(json.dumps(v, ensure_ascii=False, separators=(",", ":")))

# ---------- Köln ----------
TEAM = 65
OL = "https://api.openligadb.de/"
def res(m):
    r = sorted(m.get("matchResults") or [], key=lambda x: x["resultOrderID"])
    if not r: return None
    fin = r[-1]; ht = next((x for x in r if x["resultTypeID"] == 1), None)
    nm = fin.get("resultName") or ""
    zus = "i. E." if "Elfmeter" in nm else "n. V." if "Verl" in nm else ""
    return [fin["pointsTeam1"], fin["pointsTeam2"], [ht["pointsTeam1"], ht["pointsTeam2"]] if ht else None, zus]
def koeln_season(s):
    out = {"s": s, "lg": None, "spiele": [], "tab": None}
    for lg, name in (("bl1", "Bundesliga"), ("bl2", "2. Bundesliga"), ("dfb", "DFB-Pokal")):
        try: ms = jget(f"{OL}getmatchdata/{lg}/{s}")
        except Exception: ms = []
        mine = [m for m in ms if TEAM in (m["team1"]["teamId"], m["team2"]["teamId"])]
        if mine and lg != "dfb" and not out["lg"]:
            out["lg"] = name
            try:
                t = jget(f"{OL}getbltable/{lg}/{s}")
                out["tab"] = [[i + 1, r["teamName"], r["shortName"], r["matches"], r["won"], r["draw"], r["lost"], r["goals"], r["opponentGoals"], r["points"], r["teamInfoId"] == TEAM] for i, r in enumerate(t)]
            except Exception: pass
        for m in mine:
            out["spiele"].append({"wb": name, "r": m["group"]["groupName"], "t": m["matchDateTimeUTC"] or (m["matchDateTime"] + "Z"),
                "h": m["team1"]["teamName"], "a": m["team2"]["teamName"], "hk": m["team1"]["teamId"] == TEAM, "fin": bool(m["matchIsFinished"]),
                "e": res(m), "tore": [[g.get("matchMinute"), g.get("goalGetterName") or "", g.get("scoreTeam1"), g.get("scoreTeam2"), bool(g.get("isPenalty")), bool(g.get("isOwnGoal"))] for g in (m.get("goals") or [])]})
        time.sleep(0.3)
    out["spiele"].sort(key=lambda g: g["t"])
    if out["tab"]:
        me = next((r for r in out["tab"] if r[10]), None)
        if me: out["platz"], out["pkt"] = me[0], me[9]
    return out
if WHAT in ("koeln", "all"):
    cur = now.year if now.month >= 7 else now.year - 1
    seasons = []
    for s in range(cur - 1, 2001, -1):
        v = cached(f"koeln_{s}", lambda s=s: koeln_season(s))
        if v["spiele"]: seasons.append(v)
        print("Köln", s, v["lg"], len(v["spiele"]))
    save("koeln_hist.json", seasons)

# ---------- Aufstellungen (ESPN, kostenlos, ohne Schlüssel) ----------
ES = "https://site.api.espn.com/apis/site/v2/sports/soccer/"
def lineup(lg, eid):
    d = jget(f"{ES}{lg}/summary?event={eid}")
    out = {}
    for r in d.get("rosters") or []:
        ps = []
        for p in r.get("roster") or []:
            subs = [pl.get("clock", {}).get("displayValue", "") for pl in (p.get("plays") or []) if pl.get("substitution")]
            ps.append([p.get("jersey") or "", p["athlete"].get("displayName", ""), (p.get("position") or {}).get("abbreviation", ""),
                       bool(p.get("starter")), bool(p.get("subbedIn")), bool(p.get("subbedOut")), subs[0] if subs else ""])
        side = "h" if r.get("homeAway") == "home" else "a"
        if ps: out[side] = {"n": r["team"].get("displayName", ""), "f": r.get("formation") or "", "p": ps}
    gi = d.get("gameInfo") or {}
    v = gi.get("venue") or {}
    ref = next((o.get("displayName") for o in (gi.get("officials") or []) if "Referee" in str((o.get("position") or {}).get("name", "")) or o.get("order") == 1), None)
    out["i"] = {"v": v.get("fullName") or "", "c": (v.get("address") or {}).get("city") or "", "z": gi.get("attendance") or 0, "sr": ref or ""}
    return out
if WHAT in ("auf", "all"):
    cur = now.year if now.month >= 7 else now.year - 1
    try: old = json.load(open(os.path.join(OUT, "aufstellung.json"), encoding="utf-8"))
    except Exception: old = {}
    au = {}
    for season in (cur, cur - 1):
        evs = []
        for lg in ("ger.1", "ger.2", "ger.dfb_pokal"):
            for q in ("", "&fixture=true") if season == cur else ("",):
                try:
                    d = jget(f"{ES}{lg}/teams/122/schedule?season={season}{q}")
                    evs += [(lg, e) for e in d.get("events", [])]
                except Exception as ex: print("ESPN", lg, ex)
        for lg, e in evs:
            t = datetime.datetime.fromisoformat(e["date"].replace("Z", "+00:00"))
            done = (e.get("competitions") or [{}])[0].get("status", {}).get("type", {}).get("completed")
            if t > now + datetime.timedelta(days=60): continue
            key = t.strftime("%Y-%m-%d")
            try:
                v = cached(f"espn_{e['id']}", lambda: lineup(lg, e["id"])) if done else lineup(lg, e["id"])
            except Exception as ex:
                print("ESPN Spiel", e["id"], ex); v = None
            if v: au[key] = v
            elif key in old: au[key] = old[key]  # bei Ausfall alten Stand behalten
            time.sleep(0.2)
    save("aufstellung.json", au); print("Aufstellungen", len(au))

# ---------- Formel 1 (Jolpica, kostenlos) ----------
J = "https://api.jolpi.ca/ergast/f1/"
def f1_year(y):
    races = jget(f"{J}{y}.json?limit=100")["MRData"]["RaceTable"]["Races"]; time.sleep(0.6)
    win = {r["round"]: r["Results"][0] for r in jget(f"{J}{y}/results/1.json?limit=100")["MRData"]["RaceTable"]["Races"]}; time.sleep(0.6)
    L = jget(f"{J}{y}/driverstandings.json?limit=10")["MRData"]["StandingsTable"]["StandingsLists"]; time.sleep(0.6)
    fa = [[int(d.get("position") or i + 1), d["Driver"]["givenName"] + " " + d["Driver"]["familyName"], (d["Constructors"][-1]["name"] if d.get("Constructors") else ""), float(d["points"]), int(d["wins"])] for i, d in enumerate(L[0]["DriverStandings"])] if L else []
    te = []
    if y >= 1958:
        L = jget(f"{J}{y}/constructorstandings.json?limit=10")["MRData"]["StandingsTable"]["StandingsLists"]; time.sleep(0.6)
        te = [[int(d.get("position") or i + 1), d["Constructor"]["name"], "", float(d["points"]), int(d["wins"])] for i, d in enumerate(L[0]["ConstructorStandings"])] if L else []
    rs = []
    for r in races:
        w = win.get(r["round"])
        rs.append([r["raceName"].replace(" Grand Prix", ""), r["date"], r["Circuit"]["Location"]["locality"] + ", " + r["Circuit"]["Location"]["country"],
                   (w["Driver"]["givenName"] + " " + w["Driver"]["familyName"]) if w else "", w["Constructor"]["name"] if w else ""])
    return {"y": y, "r": rs, "fa": fa, "te": te}
if WHAT in ("f1", "all"):
    out = []
    for y in range(now.year - 1 if now.month < 12 else now.year, 1949, -1):
        try:
            v = cached(f"f1_{y}", lambda y=y: f1_year(y)) if y < now.year or now.month == 12 else f1_year(y)
            out.append(v)
        except Exception as ex: print("F1", y, ex)
    save("f1_hist.json", out); print("F1 Saisons", len(out))

# ---------- MotoGP (motogp.com, kostenlos) ----------
M = "https://api.motogp.pulselive.com/motogp/"
def mgp_year(sid, y):
    ev = jget(f"{M}v1/events?seasonYear={y}"); time.sleep(0.3)
    cal = [[e["name"].strip().title().replace("Grand Prix Of ", "GP ").replace("Gran Premio ", "GP "), e["date_start"][:10], ((e.get("circuit") or {}).get("name") or "")] for e in ev if e.get("kind") == "GP"]
    cats = jget(f"{M}v1/results/categories?seasonUuid={sid}"); time.sleep(0.3)
    cat = next((c for c in cats if c["name"].startswith("MotoGP")), None) or next((c for c in cats if "500" in c["name"]), None)
    fa = []
    if cat:
        try:
            st = jget(f"{M}v2/results/world-standings?season={sid}&category={cat['id']}&type=rider")["classification"]["rider"]
            fa = [[r["position"], r["rider"]["full_name"], r.get("team_name") or ((r.get("constructor") or {}).get("name") or ""), r["points"], r.get("race_wins", 0)] for r in st if r.get("position")][:10]
        except Exception as ex: print("MotoGP Wertung", y, ex)
    return {"y": y, "k": cat["name"].replace("™", "") if cat else "", "cal": cal, "fa": fa}
if WHAT in ("mgp", "all"):
    out = []
    for s in jget(M + "v1/results/seasons"):
        y = s["year"]
        if y >= now.year: continue
        try: out.append(cached(f"mgp_{y}", lambda s=s, y=y: mgp_year(s["id"], y)))
        except Exception as ex: print("MotoGP", y, ex)
    out.sort(key=lambda x: -x["y"]); save("mgp_hist.json", out); print("MotoGP Saisons", len(out))
