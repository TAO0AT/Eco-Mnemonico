# 04 · Dataset italiani

Per calibrare il rilevatore e misurare la trascrizione serve parlato italiano di persone anziane, con e senza decadimento cognitivo, possibilmente con le pause annotate. Nessuno di questi corpus è incluso nel repository: ognuno ha le sue condizioni di accesso.

| Corpus | Chi | Contenuto | Uso possibile | Stato |
| --- | --- | --- | --- | --- |
| **FRA** (progetto DISAGE) | Università di Napoli Federico II | 60 parlanti: 20 Alzheimer lieve, 20 MCI amnesico, 20 controlli; parlato semi-spontaneo e dialogico; test neuropsicologici | Pause e disfluenze in MCI, calibrazione del rilevatore | ✓ esiste; accesso da richiedere |
| **AKiD** | Università di Bologna (PRIN) | 126 parlanti: 42 con MCI o demenza, 42 anziani sani, 42 adulti sani; dati acustici e articolatori | Misura della trascrizione, feature acustiche | ✓ esiste; parte dei dati su Zenodo |
| **Anchise 2022** | Torino e Salento | Oltre 200 conversazioni trascritte tra anziani con demenza e operatori sanitari, in condizioni naturali | Linguaggio conversazionale, espressioni di ricerca della parola | ✓ esiste; trascrizioni, accesso da verificare |
| **CIPP-ma** | Napoli Federico II | Parlato semi-spontaneo di persone con decadimento evoluto in Alzheimer, con disfluenze e pause annotate | Pause sopra e sotto il secondo | ✓ esiste; accesso da verificare |
| **PROCESS** (ICASSP 2025) | University of Sheffield e altri | Corpus inglese: fluenza semantica e fonemica e descrizione di immagine; sani, MCI e demenza | Confronto con lo stato dell'arte; non è italiano | ✓ |

## Dettagli e fonti

- **FRA.** Dovetto, F. M., Marra, F. (2024). *The FRA Corpus from the DISease and AGEing Project*. Journal of Language and Aging Research, 2(2), 64–78. [DOI 10.15460/jlar.2024.2.2.1522](https://doi.org/10.15460/jlar.2024.2.2.1522). Interviste in tre fasi, per ottenere parlato descrittivo, conversazionale e narrativo ([IRIS](https://iris.unina.it/handle/11588/988248)).
- **AKiD.** *Acoustic and Kinematic Characteristics of Speech in Dementia*. Secondo il progetto è il più grande corpus italiano pensato per lo studio fonetico della demenza; protocolli e dataset derivati sono su Zenodo ([pagina del progetto](https://www.unibo.it/en/research/projects-and-initiatives/prin/19070/1907030542/30643)).
- **Anchise 2022.** Sigona, F., Radicioni, D. P., Gili Fivela, B., Colla, D. et al. *A computational analysis of transcribed speech of people living with dementia: The Anchise 2022 Corpus* ([PDF](https://iris.unito.it/retrieve/558c9ae1-0fcc-4279-9778-f6cd091a4abd/sigona2024computational.pdf)).
- **CIPP-ma.** Dovetto, F. M., Coppola, C., Guida, A., Pagliaro, A. C., Guarasci, R. (2024). *Silences and disfluencies in a corpus of spoken Italian produced by patients with Alzheimer's Disease*. CHIMERA 11, 31–65 ([IRIS](https://www.iris.unina.it/handle/11588/1051194)).
- **PROCESS.** Tao, F., Mirheidari, B., Pahar, M. et al. (2025). *Early Dementia Detection Using Multiple Spontaneous Speech Prompts: The PROCESS Challenge*. ICASSP 2025. [arXiv:2412.15230](https://arxiv.org/abs/2412.15230), [DOI 10.1109/ICASSP49660.2025.10889017](https://doi.org/10.1109/icassp49660.2025.10889017).

## Altri lavori italiani

- Beltrami, D., Calzà, L., Gagliardi, G., Ghidoni, E. et al. (2016). *Automatic Identification of Mild Cognitive Impairment through the Analysis of Italian Spontaneous Speech Productions*. LREC 2016 ([PDF](https://aclweb.org/anthology/L16-1331.pdf)).
- Rilevamento automatico di caratteristiche ritmiche nel parlato italiano di persone con MCI e demenza, RaPID-5 @ LREC-COLING 2024 ([PDF](https://aclanthology.org/2024.rapid-1.5.pdf)).

## Il buco

Nessuno di questi corpus contiene il fenomeno che serve davvero: **blocchi nella ricerca della parola durante conversazioni quotidiane**, annotati nel momento in cui avvengono, in persone con **Parkinson**. Le registrazioni nuove, raccolte con consenso revocabile, servono a colmare questo buco (Fase 2 della [roadmap](../docs/04-roadmap.md)).

## SER_AMPEL ⚠

Il corpus SER_AMPEL esiste: è un dataset multi-sorgente dell'Università di Milano-Bicocca per il **riconoscimento delle emozioni** nel parlato di anziani italiani, con conversazioni recitate e naturali (Grossi, A., Gasparini, F., ForItAAL 2023; [arXiv:2311.14483](https://arxiv.org/abs/2311.14483)). Può servire per studiare la voce anziana in italiano, ma **non** è annotato per pause o ricerca della parola.

Una bozza di marzo presentava 12 frasi come "esempi reali" tratte da SER_AMPEL, dal corpus FRA e da registrazioni in RSA. Le frasi non erano tracciabili a nessuna fonte, e sono state trattate come scenari sintetici ([correzioni](correzioni.md)).
