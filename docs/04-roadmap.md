# 04 · Roadmap

Fasi, non date. Ogni fase si chiude con criteri verificabili, e la successiva parte solo quando quelli sono soddisfatti.

## Fase 0 · Fondamenta verificabili

- [x] Ricerca su stack, dataset, rischi e regolatorio, con registro delle correzioni
- [x] Rilevatore di blocco v3 e scala degli indizi come implementazione di riferimento, con test
- [ ] Banco di prova su iPhone: whisper.cpp + Core ML in modalità aereo, con latenza e RAM misurate e pubblicate
- [ ] Silero VAD su iPhone: nomi reali dei tensori di input e output letti dal modello convertito (non assunti) e latenza per blocco

**Fatto quando:** i numeri misurati sono in `benchmarks/`, con script per riprodurli.

## Fase 1 · Pipeline end-to-end su iPhone

- [ ] Rilevatore v3 in Swift, che supera gli scenari di `reference/tests/`
- [ ] Microfono → VAD → trascrizione → rilevatore → indizio di livello 1 in cuffia, senza rete
- [ ] Vocabolario personale (inserimento manuale) e indizi di livello 2–4
- [ ] Video di 90 secondi, senza montaggio, che mostra la pipeline in modalità aereo

**Fatto quando:** una persona esterna al progetto può installare la build e riprodurre il video.

## Fase 2 · Dati con consenso revocabile

- [ ] Formato dati v0.1: ogni registrazione porta con sé le condizioni d'uso e lo stato del consenso
- [ ] Procedura di ritiro: cancellazione dei dati e nuovo fine-tuning dal modello base pubblico, con registro verificabile
- [ ] DPIA (valutazione d'impatto sulla protezione dei dati) prima di raccogliere qualsiasi registrazione

**Fatto quando:** un ciclo completo di ritiro e riaddestramento è stato eseguito e documentato su dati sintetici.

## Fase 3 · Co-progettazione e alpha

- [ ] Sessioni di co-progettazione con persone con Parkinson o MCI, caregiver e logopedista: quali indizi, quale voce, quali tempi
- [ ] Calibrazione delle soglie del rilevatore su parlato reale raccolto con consenso
- [ ] Alpha con un piccolo gruppo di utenti

**Fatto quando:** le soglie calibrate e i risultati dell'alpha sono pubblicati, compresi quelli negativi.

## Fase 4 · Satellite indossabile

- [ ] Prototipo con microfono MEMS, IMU e motore di vibrazione via Bluetooth Low Energy
- [ ] Guscio stampato in 3D, progettato per mani con tremore o destrezza ridotta
- [ ] File hardware pubblicati con licenza CERN-OHL-S

## Dopo

- Rilascio pubblico di app, pesi dei modelli, file hardware e formato dati 1.0.
- Guida per la localizzazione in altre lingue.
- Moduli successivi da valutare, per esempio gli indizi ritmici per il freezing della marcia. Pongono problemi di sicurezza e regolatori diversi ([`05-rischi.md`](05-rischi.md)).
