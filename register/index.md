# Ämnesregistret

Registret är masterdatan för routningen. Varje ämne är en fil i `amnen/`, och filnamnet är ämnets
id. Filhuvudet säger målet, statusen, repona och hur ämnet känns igen i varje kanal. Texten under
säger ämnets särskilda regler. `kontroll.py` läser och kontrollerar registret.

**En ny kund eller ett nytt ämne:** kopiera en fil av samma typ, fyll i den, lägg en rad här och en
post i `log.md`, och kör `python3 -I register/kontroll.py`.

**Ett ämne avvecklas:** sätt `status: avvecklad` och skriv det i `log.md`. Filen står kvar.

Fälten, alla utom `typ`, `status` och `mal` frivilliga:

| Fält | Vad |
|---|---|
| `typ` | kund, jobb, privat eller avsnitt |
| `status` | aktiv eller avvecklad |
| `mal` | målet, skrivet utan å: dit det som rör ämnet skrivs. Ett av ämnets repon med namnet under `repon`, din kunskapsbas eller ett avsnitt i en briefing (`morgonbriefen: avsnittet <Namn>`). Kunskapsbasen är repot där ditt eget hamnar, som en wiki. Har du ingen än, skriv home-repots namn |
| `mejl_domaner`, `mejl_avsandare` | hur mejlen känns igen |
| `slack_kanaler` | bevakade Slack-kanaler, som `"<id> <namn>"` |
| `kalendrar` | kalendrar som hör till ämnet |
| `nyckelord` | ord som känner igen ämnet i alla kanaler |
| `repon` | ämnets repon med `namn`, `sokvag`, `klon`, `status` och `om`. Status är tom för ett vanligt repo, annars kundläst, publikt, arkiv eller avvecklat. Ett repo med status arkiv har ingen sökväg |

Lägg till egna fält när en kanal behöver dem, och beskriv dem här.

## Kunder

- [exempel-kund](amnen/exempel-kund.md): en kund med ett context-repo

## Jobbet

- [jobbet](amnen/jobbet.md): arbetsgivaren internt

## Mitt eget

- [eget](amnen/eget.md): mina egna repon, som det här
