# Sicurezza

## Segnalare una vulnerabilità

**Non aprire una issue pubblica.** Usa la segnalazione privata di GitHub:
[Security → Report a vulnerability](https://github.com/TAO0AT/Eco-Mnemonico/security/advisories/new).

Rispondiamo appena possibile. Il progetto è mantenuto da una persona, quindi i tempi possono variare.

## Cosa conta

- Codice in `reference/` che legge, scrive o invia dati in modo non previsto.
- Dipendenze con vulnerabilità note.
- Qualsiasi modo in cui audio o testo potrebbero lasciare il dispositivo, contro [ADR-0001](docs/decisioni/ADR-0001-tutto-sul-dispositivo.md).
- Dati di persone reali finiti per errore nel repository o nella sua cronologia ([docs/07-dati.md](docs/07-dati.md)).

## Stato

Oggi il repository contiene documentazione e un'implementazione di riferimento in Python, senza app pubblicate. Non ci sono ancora versioni supportate.

---

*English:* please report vulnerabilities privately via GitHub's "Report a vulnerability" link above, never in a public issue.
