# Insamlaren för mejl

Ett exempel på en kanal. Varje kanal har en mapp med den här filen och, om den behöver, ett skript
och en `installningar.json`.

1. **Läs tillståndet** i `~/.local/state/<ditt-home>/mejl/senast.txt`, eller tidpunkten briefingen gav.
2. **Hämta mejlen** sedan dess med <ditt mejlverktyg, till exempel en plugin eller ett MCP-verktyg>.
3. **Sortera dem** på ämnena i registret efter `mejl_domaner` och `mejl_avsandare`. Det som inte
   känns igen läggs under Okänt.
4. **Ge tillbaka** per ämne: avsändare, ämnesrad, en rad om vad det gäller och om det kräver svar.

Insamlaren skickar och arkiverar ingenting.
