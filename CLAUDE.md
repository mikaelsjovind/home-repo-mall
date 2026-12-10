# <ditt namn>s home repo

Mitt home repo enligt home repo-mönstret (https://www.aihero.dev/the-home-repo-pattern).
Starta sessioner här, inte i ett enskilt repo. Härifrån når du alla repon genom ämnesregistret i
`register/` och öppnar eller klonar dem när du behöver dem.

**Principen:** <Skriv en eller två meningar om vad repot ska styra. Till exempel: jag styr allt
härifrån och dokumenterar mitt eget i <min wiki eller mina anteckningar>. Kundmaterial lagras i
kundernas repon och aldrig här.>

**Var saker hör hemma.**
- **Home-repot styr och gör:** rutiner, routning och regler, ämnesregistret i `register/`, och
  koden som rutinerna, skillsen och sessionerna kör. Ingen data som växer.
- **<Min kunskapsbas> vet:** kunskap och beslut med källa. <Ta bort raden om du inte har någon.>
- **Plugins är verktyg** mot ett system, och kan användas av andra utan mina data.
- **Kundernas repon** har kundmaterialet: avtal, beslut, möten och uppgifter.

**Var koden ligger.** Testet tas i ordning:
1. **Kan någon annan använda den utan mina data?** Då är den en plugin.
2. **Annars ligger den här**, hos det som kör den: en kanals kod i `rutiner/kanaler/<kanal>/`, ett
   uppdrags i `rutiner/uppdrag/<uppdrag>/`, en skills i `.claude/skills/<skill>/` och verktyg i
   `verktyg/`.
3. **Resultat**, som bilder och PDF:er, hamnar aldrig bredvid koden.

## Jag i korthet

<Roll, vad du arbetar med och vilka kunder du har just nu. Några rader räcker.>

## Hur du arbetar med mig

- **Kommunikation:** <språk, ton och hur kort du vill ha svaren>.
- **Beslut:** <till exempel: lägg fram två alternativ och en rekommendation i stället för en öppen fråga>.
- **Vad som får lämna systemet:** <till exempel: inga andra kunders uppgifter till en kund, inga
  timpriser och inget privat i något publicerat>.

## Rutiner

De schemalagda rutinerna i Claude-appen styrs härifrån. Instruktionerna ligger i `rutiner/` och är
versionshanterade. I appen ligger bara schemat och en prompt med en rad som pekar på filen.
**Ändra en rutin i filen här, inte i appen.**

- **`ramen.md`:** det som gäller alla rutiner.
- **`briefingar/`:** det du möter. Bara de får ett schema i appen.
- **`kanaler/<kanal>/`:** en mapp per källa, som mejl eller Slack, med insamlarens instruktion och skript.
- **`uppdrag/`:** arbete som körs vid vissa tillfällen, som en tidrapport. Briefingarna kör dem.
- **`arkiv/`:** avvecklade rutiner.

| Rutin | När | Vad |
|---|---|---|
| `briefingar/morgon.md` | <vardagar 08:30> | <Exempel. Ta bort raden eller fyll i när rutinen är schemalagd> |

## Routning

**All routning bestäms här.** Vart något hör hemma står i ämnesregistret i `register/`. Rutinerna
läser registret och har ingen egen routning.

- **Mitt eget** går till <min kunskapsbas>.
- **Kundmaterial** går till kundens repo, enligt repots egen `CLAUDE.md`.
- **Uppgifter är GitHub-issues** i det repo de hör till. Rutinerna skriver förslag på issues i
  rapporten, och de skapas med `gh issue create` först när jag säger det.
- **Det som inte känns igen** av något ämne flaggas i stället för att gissas.
- **Ingenting committas** av rutinerna.

### Ämnesregistret

Varje ämne, som en kund, jobbet internt eller ett avsnitt i en briefing, är en fil i
`register/amnen/<id>.md`. Filen säger ämnets mål och status, dess repon med sökväg och klonadress,
och hur ämnet känns igen i varje kanal. `register/index.md` listar ämnena och förklarar fälten, och
`register/log.md` säger när ämnen kom till, ändrades och avvecklades.

- **En ny kund eller ett nytt ämne** är en ny fil, en rad i indexet och en post i loggen.
- **Ett ämne avvecklas** med `status: avvecklad` och en post i loggen. Filen står kvar.
- **Kontrollen:** `python3 -I register/kontroll.py` hittar dubbla id:n, saknade fält och repon som
  inte finns lokalt. `--repon` listar alla repon. Kör den efter varje ändring i registret.

## Stora filer

Inga filer över 2 MB i mina repon. Spärren är `git-hooks/pre-commit`. Installera den i ett nytt repo
med `git config core.hooksPath ~/Dev/<du>/home/git-hooks`. Krymp bilder med `verktyg/krymp.sh`.

## Other Repos

**Registret över alla repon i `~/Dev` är ämnesregistret i `register/`.** Varje repo står under
`repon` i det ämne det hör till. Klona från klonadressen om repot saknas lokalt.

    python3 -I register/kontroll.py --repon

listar alla. Rutiner, skills och sessioner som letar efter ett repo läser där. Ett repo som saknas
där flaggas i stället för att gissas. Ett nytt repo förs in i sitt ämne när det skapas, och
kontrollen körs efteråt.
