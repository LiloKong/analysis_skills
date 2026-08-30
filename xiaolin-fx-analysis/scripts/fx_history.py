#!/usr/bin/env python3
"""SQLite store for versioned FX observations and analysis cases."""
import argparse, csv, json, sqlite3
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DB = Path(__file__).resolve().parent.parent / "data" / "fx_history.sqlite"
SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS series_catalog(
 series_id TEXT PRIMARY KEY,name TEXT NOT NULL,unit TEXT,frequency TEXT,source_url TEXT,
 metadata_json TEXT NOT NULL DEFAULT '{}',created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS observations(
 series_id TEXT NOT NULL REFERENCES series_catalog(series_id),observation_time TEXT NOT NULL,
 vintage TEXT NOT NULL,value REAL,status TEXT NOT NULL DEFAULT 'observed',transformation TEXT,
 retrieved_at TEXT NOT NULL,PRIMARY KEY(series_id,observation_time,vintage));
CREATE TABLE IF NOT EXISTS sources(
 source_id INTEGER PRIMARY KEY AUTOINCREMENT,publisher TEXT,title TEXT,url TEXT NOT NULL,
 published_at TEXT,retrieved_at TEXT NOT NULL,checksum TEXT,local_path TEXT,UNIQUE(url,retrieved_at));
CREATE TABLE IF NOT EXISTS events(
 event_id INTEGER PRIMARY KEY AUTOINCREMENT,event_time TEXT NOT NULL,country TEXT,
 category TEXT NOT NULL,title TEXT NOT NULL,expected TEXT,actual TEXT,surprise TEXT,
 source_id INTEGER REFERENCES sources(source_id),metadata_json TEXT NOT NULL DEFAULT '{}');
CREATE TABLE IF NOT EXISTS cases(
 case_id INTEGER PRIMARY KEY AUTOINCREMENT,pair TEXT NOT NULL,window_start TEXT NOT NULL,
 window_end TEXT NOT NULL,title TEXT NOT NULL,summary TEXT NOT NULL,
 confidence TEXT NOT NULL CHECK(confidence IN ('low','medium','high')),
 information_cutoff TEXT NOT NULL,artifact_path TEXT,created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS case_drivers(
 case_id INTEGER NOT NULL REFERENCES cases(case_id) ON DELETE CASCADE,rank INTEGER NOT NULL,
 driver TEXT NOT NULL,direction TEXT NOT NULL,horizon TEXT NOT NULL,mechanism TEXT NOT NULL,
 evidence TEXT,counterevidence TEXT,invalidator TEXT,PRIMARY KEY(case_id,rank));
CREATE INDEX IF NOT EXISTS idx_obs_time ON observations(series_id,observation_time);
CREATE INDEX IF NOT EXISTS idx_events_time ON events(event_time);
CREATE INDEX IF NOT EXISTS idx_cases_pair ON cases(pair,window_end);
"""

def now(): return datetime.now(timezone.utc).isoformat()
def connect(path):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(path); db.executescript(SCHEMA); return db

def main():
    p=argparse.ArgumentParser(); p.add_argument("--db",default=str(DEFAULT_DB))
    s=p.add_subparsers(dest="cmd",required=True); s.add_parser("init")
    a=s.add_parser("add-series")
    for x in ("id","name"): a.add_argument(f"--{x}",required=True)
    for x in ("unit","frequency","source-url"): a.add_argument(f"--{x}")
    a.add_argument("--metadata",default="{}")
    a=s.add_parser("import-csv")
    for x in ("series","file","date-column","value-column"): a.add_argument(f"--{x}",required=True)
    a.add_argument("--vintage"); a.add_argument("--status",default="observed"); a.add_argument("--transformation")
    a=s.add_parser("query"); a.add_argument("--series",required=True); a.add_argument("--start"); a.add_argument("--end")
    a=s.add_parser("add-case")
    for x in ("pair","start","end","title","summary"): a.add_argument(f"--{x}",required=True)
    a.add_argument("--confidence",choices=("low","medium","high"),required=True)
    a.add_argument("--information-cutoff"); a.add_argument("--artifact-path")
    z=p.parse_args(); db=connect(z.db)
    with db:
        if z.cmd=="init": print(z.db)
        elif z.cmd=="add-series":
            db.execute("""INSERT INTO series_catalog VALUES(?,?,?,?,?,?,?)
             ON CONFLICT(series_id) DO UPDATE SET name=excluded.name,unit=excluded.unit,
             frequency=excluded.frequency,source_url=excluded.source_url,metadata_json=excluded.metadata_json""",
             (z.id,z.name,z.unit,z.frequency,z.source_url,json.dumps(json.loads(z.metadata),ensure_ascii=False),now()))
        elif z.cmd=="import-csv":
            if not db.execute("SELECT 1 FROM series_catalog WHERE series_id=?",(z.series,)).fetchone():
                raise SystemExit(f"Unknown series {z.series!r}; run add-series first")
            vintage=z.vintage or now(); retrieved=now(); rows=[]
            with open(z.file,newline="",encoding="utf-8-sig") as f:
                for r in csv.DictReader(f):
                    raw=r[z.value_column].strip(); val=None if raw in ("",".","NA","N/A","null") else float(raw.replace(",",""))
                    rows.append((z.series,r[z.date_column].strip(),vintage,val,z.status,z.transformation,retrieved))
            db.executemany("INSERT OR IGNORE INTO observations VALUES(?,?,?,?,?,?,?)",rows)
            print(f"processed={len(rows)} series={z.series} vintage={vintage}")
        elif z.cmd=="query":
            q="SELECT observation_time,vintage,value,status,transformation FROM observations WHERE series_id=?"; v=[z.series]
            if z.start: q+=" AND observation_time>=?"; v.append(z.start)
            if z.end: q+=" AND observation_time<=?"; v.append(z.end)
            for r in db.execute(q+" ORDER BY observation_time,vintage",v): print("\t".join("" if x is None else str(x) for x in r))
        elif z.cmd=="add-case":
            c=db.execute("INSERT INTO cases(pair,window_start,window_end,title,summary,confidence,information_cutoff,artifact_path,created_at) VALUES(?,?,?,?,?,?,?,?,?)",
              (z.pair,z.start,z.end,z.title,z.summary,z.confidence,z.information_cutoff or now(),z.artifact_path,now()))
            print(f"case_id={c.lastrowid}")
    db.close()
if __name__=="__main__": main()
