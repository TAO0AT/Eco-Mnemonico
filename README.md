# Eco Mnemonico

**Indizi discreti, sul dispositivo, quando la parola o il ricordo si bloccano.**

Eco Mnemonico è un progetto di ricerca per un'app iPhone (e, in seguito, un piccolo indossabile) che si accorge quando una persona con malattia di Parkinson o con decadimento cognitivo lieve (MCI) si blocca a metà frase, e le offre un indizio leggero per ritrovare la parola da sola. Tutto avviene sul dispositivo: nessuna voce, trascrizione o dato lascia il telefono.

> *English summary below.*

---

## Il problema

Capita a tutti di avere una parola "sulla punta della lingua". Per chi vive con il Parkinson o con un decadimento cognitivo lieve succede più spesso, e pesa di più: la pausa si allunga, lo stress la allunga ancora, l'interlocutore completa la frase al posto tuo o cambia argomento. Molte persone, a poco a poco, smettono di partecipare alle conversazioni.

La letteratura descrive bene il fenomeno:

- Nel Parkinson le difficoltà a trovare le parole sono state documentate anche in pazienti cognitivamente integri ([Matison et al., 1982](https://content.iospress.com/articles/journal-of-parkinsons-disease/jpd230435)). Le pause silenziose più lunghe e in posizioni anomale riflettono la fatica dell'accesso lessicale ([Smith et al., 2018](https://pubs.asha.org/doi/10.1044/2018_JSLHR-L-17-0304); [Andrade et al., 2023](https://doi.org/10.3389/fnhum.2023.1102024)).
- Nell'MCI e nell'Alzheimer lieve le pause silenziose sono più frequenti e più lunghe, anche nel parlato italiano ([Dovetto, Marra, Sorrentino, 2026](https://iris.unina.it/handle/11588/1063356)).
- L'isolamento sociale è uno dei 14 fattori di rischio modificabili per la demenza individuati dalla Lancet Commission ([Livingston et al., 2024](https://doi.org/10.1016/S0140-6736(24)01296-0)). Restare nelle conversazioni conta.

Gli strumenti vocali che potrebbero aiutare, in genere, mandano le registrazioni a un server.

## L'idea

Un ricordo che non affiora spesso non è perso: è **disponibile ma non accessibile**. Lo ha mostrato sessant'anni fa l'esperimento di [Tulving e Pearlstone (1966)](https://doi.org/10.1016/S0022-5371(66)80048-8), in cui un indizio di categoria faceva riaffiorare parole che il richiamo libero non trovava. Gli studi sull'anomia mostrano che anche un indizio fonologico, cioè il suono iniziale della parola, aiuta a recuperarla ([Python et al., 2021](https://doi.org/10.3389/fnhum.2021.747391)).

Eco Mnemonico non suggerisce la frase e non parla al posto della persona. Le offre **il minimo indizio sufficiente**, e lascia a lei il recupero:

| Livello | Indizio | Esempio (parola cercata: *Mario*) |
| --- | --- | --- |
| 1 | Eco dell'ultima frase detta | «…al mercato ho incontrato…» |
| 2 | Categoria | «il vicino» |
| 3 | Suono iniziale | «Ma…» |
| 4 | Parola intera, **solo** dal vocabolario personale | «Mario» |

La parola intera arriva solo da un **vocabolario personale** inserito dalla persona e dalla famiglia: nomi, luoghi e oggetti che contano per lei. Il modello linguistico non tira a indovinare il nome di un nipote.

## Come funziona

```mermaid
flowchart LR
    A[Microfono] --> B[VAD<br/>Silero]
    B --> C[Trascrizione locale<br/>whisper.cpp]
    C --> D[Buffer volatile<br/>ultimi minuti]
    D --> E{Rilevatore<br/>di blocco}
    B --> E
    E -- blocco --> F[Selettore<br/>dell'indizio]
    V[(Vocabolario<br/>personale)] --> F
    D --> F
    F --> G[Cuffia o<br/>vibrazione]
```

1. **Ascolto**: un VAD neurale (Silero, ~2 MB) separa la voce dal silenzio.
2. **Trascrizione**: whisper.cpp trascrive in italiano sul dispositivo, con Core ML.
3. **Buffer volatile**: si tengono solo gli ultimi minuti di testo, in memoria. Niente viene salvato.
4. **Rilevatore di blocco**: combina la durata del silenzio, la probabilità di voce del VAD e la forma della frase rimasta sospesa (finisce con un articolo? con «e», «allora», «insomma»? con «come si chiama»?).
5. **Selettore dell'indizio**: sale la scala dei livelli solo se il blocco continua.
6. **Restituzione**: sussurro in cuffia o vibrazione leggera.

Dettagli in [`docs/02-architettura.md`](docs/02-architettura.md).

## Cosa c'è già, e cosa è nuovo

Rilevare un blocco nel parlato in tempo reale non è nuovo: c'è almeno un prototipo pubblico che lo fa fondendo trascrizione e VAD, e diversi sistemi propongono parole con un modello linguistico in cloud. Le scale di indizi graduati esistono, ma nelle app per gli esercizi di denominazione, non dentro la conversazione.

In una ricerca di dicembre 2026 non abbiamo trovato sistemi che mettano insieme l'indizio minimo in conversazione, la parola intera presa solo da un vocabolario personale, l'esecuzione interamente sul telefono senza conservare nulla, l'italiano e un consenso revocabile anche sui modelli. Analisi completa, con i limiti della ricerca: [`research/07-lavori-correlati.md`](research/07-lavori-correlati.md).

## Principi

- **Tutto sul dispositivo.** Nessuna chiamata cloud per voce, testo o dati d'uso. Un componente che richiede il cloud viene scartato.
- **Il minimo indizio sufficiente.** L'obiettivo è che la persona ritrovi la parola, non che l'app la dica.
- **Consenso revocabile davvero.** Chi partecipa alla ricerca può ritirarsi. I suoi dati vengono cancellati e il fine-tuning viene rifatto dal modello base pubblico senza di lui, con un registro verificabile ([ADR-0006](docs/decisioni/ADR-0006-consenso-revocabile.md)).
- **Benessere, non diagnosi.** Eco Mnemonico non diagnostica né monitora una malattia: aiuta a conversare. Il confine con il dispositivo medico è una scelta di progetto ([`docs/06-regolatorio-e-privacy.md`](docs/06-regolatorio-e-privacy.md)).
- **Onestà sulle prove.** Ogni affermazione nella ricerca è marcata come verificata, corretta, scartata o ipotesi.

## Stato del progetto (dicembre 2026)

Questo repository è all'inizio, e lo diciamo chiaramente.

| Componente | Stato |
| --- | --- |
| Ricerca su stack, dataset, rischi e regolatorio | Fatta, documentata in [`research/`](research/) |
| Rilevatore di blocco v3 (ibrido neurale + lessicale) | Progettato; implementazione di riferimento in Python in [`reference/`](reference/) |
| Validazione del rilevatore | Solo scenari **sintetici** di parlato italiano anziano, non dati reali |
| App iOS end-to-end | Non ancora |
| Test con persone | Non ancora |

Il dettaglio, con quello che manca, è in [`docs/03-stato-del-progetto.md`](docs/03-stato-del-progetto.md).

## Provare l'implementazione di riferimento

Serve solo Python 3.10 o superiore, senza dipendenze:

```bash
cd reference
python -m unittest discover -s tests -v
python -m eco_mnemonico.demo
```

## Mappa del repository

```
docs/        visione, architettura, stato, roadmap, rischi, regolatorio, decisioni (ADR)
research/    la ricerca fatta finora, ordinata per tema, con fonti e ipotesi aperte
reference/   implementazione di riferimento in Python del rilevatore e del selettore di indizi
```

## Chi c'è dietro

Il progetto è ideato e mantenuto da **Giorgio Filosto**, fisioterapista e sviluppatore indipendente. Nel lavoro clinico vede spesso la stessa scena: una persona si ferma a metà frase, la parola non arriva, e lo stress del momento allunga il blocco.

## Contribuire

Il progetto cerca soprattutto:

- logopedisti, neuropsicologi e fisioterapisti che lavorano con persone con Parkinson o MCI;
- persone con Parkinson o MCI, e chi se ne prende cura, disposte a co-progettare gli indizi;
- sviluppatori con esperienza di Core ML, whisper.cpp o llama.cpp su iOS;
- linguisti computazionali che lavorano sull'italiano parlato.

Apri una issue per presentarti. **Non caricare mai registrazioni o trascrizioni di persone reali in questo repository** ([`docs/07-dati.md`](docs/07-dati.md)).

## Licenze

- Codice: [Apache-2.0](LICENSE)
- Documentazione e ricerca: [CC BY 4.0](LICENSE-docs.md)
- I file hardware, quando ci saranno, useranno CERN-OHL-S.

Le dipendenze e i modelli di terzi hanno le loro licenze; vedi [`research/03-stack-on-device.md`](research/03-stack-on-device.md).

---

## English summary

**Eco Mnemonico: private, on-device cues when speech and memory freeze.**

People with Parkinson's disease or mild cognitive impairment often freeze mid-sentence: the word or name does not come, the pause grows, and stress makes it longer. Many stop joining conversations.

Eco Mnemonico is a research project for an iPhone app, later paired with a small open-hardware wearable, that notices a freeze as it starts and offers the *smallest sufficient cue*: an echo of the last phrase, the category, or the first sound of the word. The full word comes only from a personal vocabulary entered by the user and their family. Speech recognition (whisper.cpp), voice-activity detection (Silero VAD) and the freeze detector all run on the device. No audio or text leaves the phone.

Real-time stall detection itself is not new (at least one public prototype fuses verbatim transcription and VAD), and graded cueing hierarchies exist in naming-practice apps. What we did not find, in a December 2026 search, is the combination of in-conversation minimal cues, whole words drawn only from a personal vocabulary, fully on-device processing with nothing stored, Italian, and model-level consent withdrawal (see `research/07-lavori-correlati.md`).

Two commitments shape the design: everything runs locally, and consent to research data can be withdrawn in practice. When a participant withdraws, their data is deleted and the fine-tune is re-run from the public base model without it.

**Status (December 2026):** research and design documented; a dependency-free Python reference implementation of the hybrid freeze detector and the cue ladder, tested only on synthetic Italian scenarios. No end-to-end iOS app and no user testing yet. Documentation is in Italian; issues in English are welcome.

Maintained by **Giorgio Filosto**, physiotherapist and independent builder.
