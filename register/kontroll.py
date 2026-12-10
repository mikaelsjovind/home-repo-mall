"""Läser och kontrollerar ämnesregistret i register/amnen/.

    python3 -I register/kontroll.py            kontrollerar registret
    python3 -I register/kontroll.py --repon    listar alla repon
    python3 -I register/kontroll.py --tabell   listar alla ämnen

Varje ämne är en markdownfil, register/amnen/<id>.md. Filnamnet är ämnets id. Filhuvudet mellan
två rader med `---` är en enkel delmängd av YAML:

    nyckel: värde
    nyckel: [a, b, "c d"]
    nyckel:
      - namn: x
        sokvag: ~/Dev/x

Skriptet använder bara standardbiblioteket. Rutiner och skills kan importera `amnen()` för att få
registret som en lista.
"""
import os
import pathlib
import re
import sys

REGISTER = pathlib.Path(__file__).resolve().parent
AMNEN = REGISTER / "amnen"

TYPER = {"kund", "jobb", "privat", "avsnitt"}
STATUS = {"aktiv", "avvecklad"}
REPOSTATUS = {"kundläst", "publikt", "arkiv", "avvecklat"}
KRAVS = ("typ", "status", "mal")
# Identifierare som bara får höra till ett ämne, så att routningen blir entydig.
UNIKA = ("mejl_domaner", "mejl_avsandare", "slack_kanaler", "kalendrar")


class RegisterFel(Exception):
    pass


def _skalar(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def _lista(v):
    inre = v.strip()[1:-1].strip()
    if not inre:
        return []
    return [_skalar(x) for x in re.findall(r'"[^"]*"|\'[^\']*\'|[^,]+', inre) if x.strip()]


def _varde(v):
    return _lista(v) if v.strip().startswith("[") else _skalar(v)


def tolka_filhuvud(text, fil="?"):
    """Tolkar filhuvudet. Ger (data, brödtext)."""
    rader = text.split("\n")
    if not rader or rader[0].strip() != "---":
        raise RegisterFel(f"{fil}: filhuvudet saknas")
    try:
        slut = next(i for i in range(1, len(rader)) if rader[i].strip() == "---")
    except StopIteration:
        raise RegisterFel(f"{fil}: filhuvudet avslutas inte med ---")
    data, nyckel, post = {}, None, None
    for nr, rad in enumerate(rader[1:slut], start=2):
        if not rad.strip() or rad.lstrip().startswith("#"):
            continue
        indrag = len(rad) - len(rad.lstrip())
        s = rad.strip()
        if indrag == 0:
            m = re.match(r"^([a-z_]+):\s*(.*)$", s)
            if not m:
                raise RegisterFel(f"{fil}:{nr}: kan inte tolka raden: {s}")
            nyckel, v = m.group(1), m.group(2)
            data[nyckel] = [] if v == "" else _varde(v)
            post = None
        elif s.startswith("- "):
            if nyckel is None or not isinstance(data.get(nyckel), list):
                raise RegisterFel(f"{fil}:{nr}: listpost utan nyckel")
            m = re.match(r"^([a-z_]+):\s*(.*)$", s[2:])
            if not m:
                raise RegisterFel(f"{fil}:{nr}: kan inte tolka listposten: {s}")
            post = {m.group(1): _varde(m.group(2))}
            data[nyckel].append(post)
        else:
            m = re.match(r"^([a-z_]+):\s*(.*)$", s)
            if not m or post is None:
                raise RegisterFel(f"{fil}:{nr}: kan inte tolka raden: {s}")
            post[m.group(1)] = _varde(m.group(2))
    return data, "\n".join(rader[slut + 1:]).strip()


def amnen():
    """Alla ämnen, sorterade på id, som dictar med filhuvudets fält och `id` och `text`."""
    if not AMNEN.is_dir():
        raise RegisterFel(f"registret saknas ({AMNEN})")
    ut = []
    for f in sorted(AMNEN.glob("*.md")):
        data, text = tolka_filhuvud(f.read_text(encoding="utf-8"), f.name)
        data["id"], data["text"] = f.stem, text
        ut.append(data)
    return ut


def platshallare(v):
    return isinstance(v, str) and "<" in v and ">" in v


def kontrollera(alla):
    fel, varningar = [], []
    index = (REGISTER / "index.md").read_text(encoding="utf-8")
    sedda, repon = {}, {}
    for a in alla:
        aid = a["id"]
        for k in KRAVS:
            if not a.get(k):
                fel.append(f"{aid}: fältet {k} saknas")
        if a.get("typ") and a["typ"] not in TYPER:
            fel.append(f"{aid}: okänd typ {a['typ']}")
        if a.get("status") and a["status"] not in STATUS:
            fel.append(f"{aid}: okänd status {a['status']}")
        if f"amnen/{aid}.md" not in index:
            varningar.append(f"{aid}: saknas i index.md")
        for k in UNIKA:
            for v in a.get(k) or []:
                if v in sedda and sedda[v] != aid:
                    fel.append(f"{v} ({k}) finns i både {sedda[v]} och {aid}")
                sedda[v] = aid
        for r in a.get("repon") or []:
            namn = r.get("namn")
            if not namn:
                fel.append(f"{aid}: ett repo saknar namn")
                continue
            if namn in repon:
                fel.append(f"repot {namn} finns i både {repon[namn]} och {aid}")
            repon[namn] = aid
            status = r.get("status", "")
            if status and status not in REPOSTATUS:
                fel.append(f"{aid}: {namn} har okänd status {status}")
            if not r.get("klon"):
                varningar.append(f"{aid}: {namn} saknar klonadress")
            sokvag = r.get("sokvag")
            if status == "arkiv":
                if sokvag:
                    fel.append(f"{aid}: {namn} är arkiv men har en sökväg")
            elif not sokvag:
                fel.append(f"{aid}: {namn} saknar sökväg")
            elif platshallare(sokvag):
                varningar.append(f"{aid}: {namn} har en platshållare som sökväg")
            elif not pathlib.Path(os.path.expanduser(sokvag)).is_dir():
                varningar.append(f"{aid}: {namn} finns inte lokalt ({sokvag}), klona från {r.get('klon')}")
    return fel, varningar


def lista_repon(alla):
    for a in alla:
        for r in a.get("repon") or []:
            print("\t".join([a["id"], r.get("namn", ""), r.get("sokvag", ""), r.get("klon", ""),
                             r.get("status", ""), r.get("om", "")]))


def tabell(alla):
    for a in alla:
        print("\t".join([a["id"], a.get("typ", ""), a.get("status", ""), str(a.get("mal", ""))]))


def main(argv):
    try:
        alla = amnen()
    except RegisterFel as e:
        print(f"Fel: {e}", file=sys.stderr)
        return 1
    fel, varningar = kontrollera(alla)
    print(f"Registret: {len(alla)} ämnen, {len(fel)} fel, {len(varningar)} varningar.")
    for f in fel:
        print(f"  fel: {f}")
    for v in varningar:
        print(f"  varning: {v}")
    if "--repon" in argv:
        lista_repon(alla)
    if "--tabell" in argv:
        tabell(alla)
    return 1 if fel else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
