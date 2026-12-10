# Mina regler för alla sessioner

Den här filen läses in i varje session, oavsett vilket repo den startar i. Den är
`~/.claude/CLAUDE.md`, en symlänk till `config/claude-anvandarniva.md` i mitt home repo, och ändras där.
Här står bara regler och pekare, aldrig något privat eller om någon kund.

## Registret över repon

Registret över alla repon i `~/Dev` är ämnesregistret i `~/Dev/<du>/home/register/`.
`python3 -I ~/Dev/<du>/home/register/kontroll.py --repon` listar dem. Rutiner, skills och sessioner
som letar efter ett repo läser där.

När en session skapar, ersätter eller avvecklar ett repo, eller ändrar vad ett repo gör, uppdaterar
den registret i samma arbete: repot förs in i sitt ämnes fil, och kontrollen körs efteråt. Går det
inte, skriver sessionen i sin sammanfattning vad som ska ändras i registret.
