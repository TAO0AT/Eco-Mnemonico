# 07 · Politica sui dati del repository

## Regola

**Questo repository non contiene, e non deve mai contenere, registrazioni, trascrizioni o dati di persone reali.** Vale per issue, pull request, allegati, esempi e test.

## Cosa si può caricare

- Scenari **sintetici**, scritti a mano o generati, chiaramente marcati come tali (vedi [`reference/tests/scenarios.json`](../reference/tests/scenarios.json)).
- Audio sintetico (sintesi vocale) per i test, con lo script che lo genera.
- Statistiche aggregate e anonime, quando ci saranno, con il metodo per riprodurle.
- Riferimenti a corpus pubblici, mai i loro contenuti, che restano soggetti alle loro licenze.

## Se carichi per errore dati reali

Apri subito una issue senza riportare il contenuto, oppure scrivi ai maintainer. I dati verranno rimossi anche dalla cronologia git.

## Il formato con consenso revocabile

Per la ricerca il progetto definirà un formato aperto in cui ogni registrazione porta con sé:

- l'identificativo pseudonimo del partecipante;
- gli usi consentiti (calibrazione, fine-tuning, pubblicazione di statistiche aggregate);
- la data e la versione del consenso;
- lo stato del consenso (attivo o ritirato) e la data dell'eventuale ritiro.

La specifica arriverà nella Fase 2 della [roadmap](04-roadmap.md).
