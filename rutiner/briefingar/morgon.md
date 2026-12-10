---
rutin: morgonbrief
titel: "Morgonbrief"
schema: "30 8 * * 1-5"
nar: vardagar 08:30
beskrivning: "Exempel: kör insamlarna och ger dagens briefing med det som kräver mig, dagen och det nya per ämne."
---

# Morgonbrief

Läs `rutiner/ramen.md` först. Briefingen ska gå att läsa på några minuter, och allt som kräver mig
ska gå att agera på i samma session.

I Claude-appen schemaläggs rutinen med en prompt på en rad:

    Läs ~/Dev/<du>/home/rutiner/briefingar/morgon.md och följ den.

## Tillstånd

    TILLSTAND=~/.local/state/<ditt-home>/morgonbrief/senast.txt

Filen har en rad, tidpunkten då förra briefingen var klar. Saknas den, använd förra vardagens 08:00.

## 1. Läs registret

Kör `python3 -I register/kontroll.py --tabell` och läs ämnena som är aktiva.

## 2. Insamlarna

Kör varje kanal i `rutiner/kanaler/` som en subagent, med tidpunkten i tillståndet. Varje
insamlare följer sin `insamlare.md` och ger tillbaka det nya sorterat på ämnena.

## 3. Dagen

Läs dagens möten i kalendern och de issues som har en frist i dag eller i morgon, i repona i
registret.

## 4. Briefingen

Skriv rapporten enligt ramen: Att ta ställning till, Dagen, och Sammanställning per ämne.

## 5. Avsluta

Skriv tidpunkten till tillståndet.
