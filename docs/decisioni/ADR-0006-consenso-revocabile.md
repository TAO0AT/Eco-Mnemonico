# ADR-0006 · Consenso revocabile anche sui modelli

**Stato:** accettata

## Contesto

Calibrare il rilevatore e adattare la trascrizione al parlato anziano richiede registrazioni di persone reali, che sono dati relativi alla salute (art. 9 GDPR). In molti sistemi il ritiro del consenso cancella i file ma lascia intatto il modello già addestrato con quei file.

## Decisione

1. Ogni registrazione porta con sé le proprie condizioni d'uso e lo stato del consenso, in un formato aperto ([`07-dati.md`](../07-dati.md)).
2. Le registrazioni restano su una macchina dedicata e cifrata, usata solo per il progetto.
3. Al ritiro di un partecipante: cancellazione dei suoi file, poi **nuovo fine-tuning dal modello base pubblico** senza quei dati, poi pubblicazione di una voce di registro verificabile (hash del dataset prima e dopo, versione del modello risultante).

Non si riaddestra da zero: si ripete il fine-tuning partendo dal modello base pubblico, che quei dati non li ha mai visti.

## Conseguenze

- Il ciclo di fine-tuning deve essere abbastanza rapido da ripetersi di routine. I tempi vanno **misurati**, non stimati.
- I modelli rilasciati hanno una versione legata allo stato del consenso dei dati usati.
- Il metodo è riutilizzabile da altri progetti che addestrano su dati vocali o biometrici sensibili.
