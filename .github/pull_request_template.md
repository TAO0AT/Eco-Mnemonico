## Cosa cambia e perché

<!-- Breve. Collega la issue se c'è: "Chiude #12". -->

## Controlli

- [ ] Nessuna registrazione, trascrizione o dato di persone reali ([docs/07-dati.md](../docs/07-dati.md)).
- [ ] Niente diagnosi, punteggi clinici, monitoraggio della malattia o invio di dati a server ([ADR-0001](../docs/decisioni/ADR-0001-tutto-sul-dispositivo.md), [ADR-0002](../docs/decisioni/ADR-0002-benessere-non-diagnosi.md)).
- [ ] Le affermazioni nuove in `research/` hanno una fonte primaria con link.
- [ ] Se correggo un errore, l'ho aggiunto a `research/correzioni.md`.
- [ ] Se tocco `reference/`, i test passano (`python -m unittest discover -s tests`) e un comportamento nuovo ha uno scenario in `tests/scenarios.json`.
