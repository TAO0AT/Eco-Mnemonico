# Contribuire

Grazie per l'interesse. Il progetto è all'inizio: il contributo più utile oggi è l'esperienza di chi lavora con persone con Parkinson o MCI, e di chi sa far girare modelli vocali su iPhone.

## Come

- **Issue** per domande, critiche, fonti mancanti o errori. Italiano o inglese.
- **Pull request** piccole e con una spiegazione del perché.
- Le affermazioni fattuali in `research/` hanno una fonte con link. Se una cifra non ha fonte primaria, non entra.
- Se trovi un errore in un documento, la correzione va anche in [`research/correzioni.md`](research/correzioni.md).
- Per il codice di `reference/`: i test devono passare (`python -m unittest discover -s tests`), e un comportamento nuovo va accompagnato da uno scenario in `tests/scenarios.json`.

## La regola sui dati

**Mai registrazioni, trascrizioni o dati di persone reali**, nemmeno anonimizzati a mano, nemmeno in una issue. Solo scenari sintetici dichiarati. Vedi [`docs/07-dati.md`](docs/07-dati.md).

## Il confine regolatorio

Le proposte che aggiungono diagnosi, punteggi clinici, monitoraggio della malattia o invio di dati a server vengono rifiutate per scelta di progetto ([ADR-0001](docs/decisioni/ADR-0001-tutto-sul-dispositivo.md), [ADR-0002](docs/decisioni/ADR-0002-benessere-non-diagnosi.md)).
