---
typ: kund
status: aktiv
# mal är målet: dit det som rör kunden skrivs. Här är det kundens context-repo, med samma
# namn som under repon nedan.
mal: exempel-kund-context
mejl_domaner: [exempelkund.se]
slack_kanaler: ["C0000000000 ext-exempelkund"]
nyckelord: [Exempelkund]
repon:
  - namn: exempel-kund-context
    sokvag: ~/Dev/exempel-kund/exempel-kund-context
    klon: https://github.com/<org>/exempel-kund-context.git
    om: kundens context-repo med beslut, möten och issues
  - namn: exempel-kund-app
    sokvag: ~/Dev/exempel-kund/exempel-kund-app
    klon: https://github.com/<org>/exempel-kund-app.git
    om: koden vi levererar
---

# Exempelkund

Byt namn på filen till kundens id och fyll i fälten. Här skriver du kundens särskilda regler, till
exempel vilka uppgifter som inte får lämna kundens repo eller vem som är kontaktperson för vad.
