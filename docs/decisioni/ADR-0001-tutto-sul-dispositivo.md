# ADR-0001 · Tutto sul dispositivo

**Stato:** accettata

## Contesto

La voce di una persona con una condizione neurologica, e di chi le parla, è un dato tra i più intimi. Gli strumenti vocali più diffusi mandano l'audio a un server. Strutture sanitarie, case di cura e famiglie hanno buoni motivi per diffidarne.

## Decisione

VAD, trascrizione, rilevamento del blocco, selezione dell'indizio e sintesi vocale girano sul telefono. L'app funziona in modalità aereo. Non c'è telemetria.

Qualsiasi componente che richieda il cloud per funzionare viene scartato, anche se migliore.

## Conseguenze

- I modelli devono essere piccoli: VAD di qualche MB, trascrizione con un modello Whisper ridotto, modello linguistico da 1–2 miliardi di parametri al massimo.
- La qualità della trascrizione sarà inferiore a quella dei servizi cloud. Va compensata con il fine-tuning locale e con un rilevatore che non dipende dalla trascrizione perfetta.
- La dimostrazione chiave del progetto è un video in modalità aereo.
