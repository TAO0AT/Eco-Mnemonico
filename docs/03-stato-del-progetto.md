# 03 · Stato del progetto

*Aggiornato al 5 dicembre 2026.*

Questa pagina dice cosa esiste e cosa no. Se un'affermazione altrove nel repository sembra promettere di più, vale questa pagina.

## Cosa esiste

| Elemento | Dove | Note |
| --- | --- | --- |
| Concetto, architettura e principi di progetto | [`docs/`](.) | Sviluppati da marzo 2026 |
| Ricerca su stack on-device, dataset italiani, rischi e regolatorio | [`research/`](../research/) | Ogni voce marcata ✓ / ⚠ / ✗ / H |
| Registro delle correzioni (cose che avevamo sbagliato) | [`research/correzioni.md`](../research/correzioni.md) | Lo teniamo apposta |
| Rilevatore di blocco v3, implementazione di riferimento | [`reference/`](../reference/) | Python puro, senza dipendenze |
| Scala degli indizi a 4 livelli, implementazione di riferimento | [`reference/`](../reference/) | Python puro |
| Test su scenari sintetici di parlato italiano | [`reference/tests/`](../reference/tests/) | Scenari scritti a mano, **non** dati reali |

L'implementazione di riferimento è la specifica eseguibile del comportamento. La versione iOS (Swift) dovrà superare gli stessi scenari.

## Cosa non esiste ancora

- **Nessuna app iOS.** Nessun progetto Xcode, nessuna build su iPhone. L'integrazione di whisper.cpp e llama.cpp su iOS è stata studiata nella documentazione ufficiale, ma non ancora eseguita.
- **Nessuna misura reale** di latenza, memoria, temperatura o batteria su iPhone.
- **Nessuna validazione su parlato reale.** Il rilevatore è stato provato solo su scenari sintetici. La calibrazione delle soglie richiede parlato reale di persone anziane o con Parkinson, raccolto con consenso.
- **Nessun test con utenti** e nessuna sessione di co-progettazione svolta.
- **Nessun modello addestrato** per questo progetto.
- **Nessun hardware.**

## Prossimi passi, in ordine

1. **Banco di prova su iPhone**: whisper.cpp con Core ML su un iPhone reale, misurando latenza, RAM e temperatura dopo 30 minuti. In modalità aereo.
2. **Porting del rilevatore v3 in Swift**, con gli stessi scenari di test dell'implementazione Python.
3. **Pipeline minima end-to-end**: microfono → VAD → trascrizione → rilevatore → indizio di livello 1 (eco), output su console e in cuffia.
4. **Calibrazione** delle soglie su parlato reale: corpus italiani esistenti con le loro licenze, poi registrazioni nuove con consenso revocabile ([`07-dati.md`](07-dati.md)).
5. **Co-progettazione degli indizi** con persone con Parkinson o MCI, caregiver e un logopedista.

La roadmap completa è in [`04-roadmap.md`](04-roadmap.md).
