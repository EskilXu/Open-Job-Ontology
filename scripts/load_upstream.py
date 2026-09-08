#!/usr/bin/env python3
"""
load_upstream.py — download ESCO / O*NET and build local lookup tables (skeleton).

ESCO CSV bundles require accepting terms on the ESCO portal; O*NET database
downloads are direct. This script therefore:
  1. prints the exact URLs to fetch manually (or with your own credentials),
  2. expects the files under ./upstream/, and
  3. builds three SQLite tables: esco_occupations, esco_skills, onet_crosswalk,
     then joins data/roles.csv anchors to them and reports unmatched anchors.

Run:  python3 scripts/load_upstream.py
"""
import csv, os, sqlite3, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UP = os.path.join(ROOT, "upstream")
DB = os.path.join(ROOT, "upstream", "ontology.sqlite")

SOURCES = {
    "ESCO v1.2.1 CSV (occupations_en.csv, skills_en.csv, occupationSkillRelations_en.csv)":
        "https://esco.ec.europa.eu/en/use-esco/download",
    "ESCO–O*NET crosswalk (mapping table)":
        "https://esco.ec.europa.eu/en/about-esco/data-science-and-esco/crosswalk-between-esco-and-onet",
    "O*NET 31.x Database (text / SQL)":
        "https://www.onetcenter.org/database.html",
}

EXPECTED = {
    "esco_occupations": "occupations_en.csv",
    "esco_skills": "skills_en.csv",
    "esco_occ_skill": "occupationSkillRelations_en.csv",
    "onet_occupations": "Occupation Data.txt",
    "onet_skills": "Skills.txt",
    "onet_knowledge": "Knowledge.txt",
    "onet_abilities": "Abilities.txt",
    "onet_work_activities": "Work Activities.txt",
    "esco_onet_crosswalk": "esco_onet_crosswalk.csv",
}

def main():
    os.makedirs(UP, exist_ok=True)
    missing = [f for f in EXPECTED.values() if not os.path.exists(os.path.join(UP, f))]
    if missing:
        print("Place these files under ./upstream/ first:\n")
        for name, url in SOURCES.items():
            print(f"  - {name}\n    {url}")
        print("\nMissing:", ", ".join(missing))
        sys.exit(1)

    con = sqlite3.connect(DB)
    def load(table, fname, delim):
        with open(os.path.join(UP, fname), encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f, delimiter=delim))
        if not rows: return
        cols = list(rows[0].keys())
        con.execute(f'DROP TABLE IF EXISTS "{table}"')
        con.execute(f'CREATE TABLE "{table}" ({",".join(f"[{c}] TEXT" for c in cols)})')
        con.executemany(f'INSERT INTO "{table}" VALUES ({",".join("?"*len(cols))})', [[r[c] for c in cols] for r in rows])
        print(f"{table}: {len(rows)} rows")
    for t, f in EXPECTED.items():
        load(t, f, "\t" if f.endswith(".txt") else ",")
    con.commit()

    # join role anchors
    roles = list(csv.DictReader(open(os.path.join(ROOT, "data", "roles.csv"), encoding="utf-8")))
    esco_codes = {r[0] for r in con.execute('SELECT code FROM esco_occupations')}
    onet_codes = {r[0] for r in con.execute('SELECT [O*NET-SOC Code] FROM onet_occupations')}
    unmatched = []
    for r in roles:
        e = r["esco"].split(" · ")[0].strip()
        o = r["onet"].split(" · ")[0].strip()
        if e and e != "—" and "(group)" not in e and e not in esco_codes: unmatched.append((r["role_id"], "ESCO", e))
        if o and o != "—" and o not in onet_codes: unmatched.append((r["role_id"], "O*NET", o))
    print(f"\nrole anchors checked: {len(roles)}; unmatched: {len(unmatched)}")
    for u in unmatched: print("  ", *u)

if __name__ == "__main__":
    main()
