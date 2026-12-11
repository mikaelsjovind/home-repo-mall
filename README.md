# home-repo-mall

En tom mall för ett home repo enligt [the home repo pattern](https://www.aihero.dev/the-home-repo-pattern): ett repo där du startar dina Claude Code-sessioner och som styr resten. Härifrån når Claude alla dina repon genom ett register, och här står reglerna, rutinerna och routningen som säger var saker hör hemma.

Mallen bygger på Mikael Sjövinds home repo och har samma struktur, men utan innehåll.

## Kom igång

1. **Klona och byt namn.** Klona mallen till `~/Dev/<du>/home` eller var du vill ha den, och koppla den till ett eget privat repo.
2. **Fyll i `CLAUDE.md`.** Skriv vem du är, hur Claude ska arbeta med dig och var dina saker hör hemma. Allt inom `<...>` är platshållare.
3. **För in dina repon i registret.** Kopiera `register/amnen/exempel-kund.md` för varje kund, och fyll i `eget.md` med dina egna repon och `jobbet.md` med arbetsgivarens interna. Fältet `mal` är målet, dit det som rör ämnet skrivs: för en kund är det kundens context-repo, och för ditt eget är det din kunskapsbas, som en wiki från [llm-wiki-mall](https://github.com/mikaelsjovind/llm-wiki-mall). Har du ingen kunskapsbas än, skriv home-repots namn så länge. Kör sedan kontrollen:

   ```bash
   python3 -I register/kontroll.py --repon
   ```

4. **Gör reglerna globala.** Länka användarreglerna så att de gäller i alla sessioner, också de som startar i andra repon:

   ```bash
   ln -s "$PWD/config/claude-anvandarniva.md" ~/.claude/CLAUDE.md
   ```

   Har du redan en `~/.claude/CLAUDE.md`, flytta in innehållet i `config/claude-anvandarniva.md` först.

5. **Installera spärren mot stora filer** i varje repo du vill skydda:

   ```bash
   git config core.hooksPath ~/Dev/<du>/home/git-hooks
   ```

6. **Lägg till rutiner när du behöver dem.** Börja utan. När något återkommer, som en morgonbriefing eller en veckorapport, skriv instruktionen i `rutiner/` och schemalägg den i Claude-appen med en prompt som bara pekar på filen.

## Strukturen

| Mapp | Vad |
|---|---|
| `CLAUDE.md` | Principen, var saker hör hemma, hur Claude arbetar med dig och hur routningen går |
| `config/` | Användarreglerna som `~/.claude/CLAUDE.md` länkar till |
| `register/` | Ämnesregistret: en fil per kund, uppdrag eller ämne, med repona och hur ämnet känns igen. `kontroll.py` kontrollerar det |
| `rutiner/` | Instruktionerna till schemalagda rutiner: den gemensamma ramen, briefingar, kanaler och uppdrag |
| `.claude/skills/` | Skills som bara rör dig och därför inte hör hemma i en plugin |
| `verktyg/` | Små skript som sessioner, skills och hooks använder |
| `git-hooks/` | `pre-commit` som stoppar filer över 2 MB |

## Tre tumregler

- **Registret är sanningen om var saker finns.** Ett repo som inte står i registret finns inte för rutinerna. Be Claude föra in nya repon när de skapas.
- **Uppgifter är GitHub-issues** i det repo de hör till. Det som ska göras är en issue, och det som är sant efteråt är en sida eller en rad i `CLAUDE.md`.
- **Styrningen ligger hos dig.** Kundmaterial ligger i kundens repo och nås genom registret. Home-repot har regler och pekare, inte kunddata.

Avsluta gärna varje session med `/wrap-up` från Weapps marketplace, så hamnar lösa trådar som issues innan sessionen arkiveras.
