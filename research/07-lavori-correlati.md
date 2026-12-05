# 07 · Lavori correlati

*Ricerca del 5 dicembre 2026 su letteratura, repository, brevetti e prodotti. La prima raccolta è stata fatta con una ricerca bibliografica assistita, poi ogni voce è stata verificata sulla fonte primaria. Le voci che non abbiamo potuto verificare sono segnate.*

## In breve

Nella ricerca non abbiamo trovato un sistema che metta insieme tutti questi elementi: rilevamento del blocco della parola in conversazione naturale, scala di indizi minimi con la parola intera presa solo da un vocabolario personale, esecuzione interamente sul dispositivo senza conservare audio, italiano. **I singoli pezzi esistono già**, e alcuni sono molto vicini. In particolare, il rilevamento del blocco che fonde trascrizione verbatim e VAD è già stato prototipato da altri (Echo, sotto).

Questo cambia come presentiamo il progetto: il contributo non è "rilevare il blocco", ma **come si risponde al blocco** (indizio minimo, vocabolario personale, niente parole indovinate da un modello), **dove** (sul telefono, senza conservare nulla), **in quale lingua** (italiano) e **con quale gestione del consenso**.

## I lavori più vicini

### Echo · prototipo HackMIT 2026 ✓

[github.com/ericyan534-dev/echo](https://github.com/ericyan534-dev/echo). Co-pilota in tempo reale per persone con afasia o anomia: rileva quando la persona si blocca e propone la parola in 1–2 secondi.

- **Rilevamento:** due canali. Una trascrizione verbatim (CrisperWhisper, lato server) che conserva i riempitivi; un canale acustico con Silero VAD, un modello per cinque tipi di disfluenza e un rilevatore di prolungamenti. Una macchina a stati deterministica li fonde; tra gli inneschi c'è una pausa di 1,3 s.
- **Risultati dichiarati:** 36 blocchi rilevati su 39, circa 540 ms prima di un sistema basato solo sulla trascrizione, nessun falso positivo su 120 s di parlato fluente. **Su flussi sintetici**, non su parlato afasico registrato.
- **Risposta:** predice la parola con un modello linguistico (DeepSeek, Gemini o Claude; esiste anche un'opzione locale). La mostra su schermo e la legge con la sintesi vocale del browser.
- **Stato:** prototipo con 2 commit, nessuna licenza dichiarata, inglese.

**Rispetto a Eco Mnemonico:** il rilevatore è concettualmente molto simile al nostro v3, e su un punto più avanzato (canale acustico per disfluenze e prolungamenti). La differenza sta nella risposta: Echo indovina la parola con un modello linguistico, noi diamo l'indizio minimo e prendiamo la parola intera solo dal vocabolario personale. Il codice non ha licenza, quindi **non è riutilizzabile**. Le idee si citano.

### Memoro e Memoro 2 · MIT Media Lab ✓ / ⚠

- **Memoro** (CHI 2024; Zulfikar, Chan, Maes; [DOI 10.1145/3613904.3642450](https://doi.org/10.1145/3613904.3642450)). Assistente di memoria indossabile: cattura l'audio con una cuffia a conduzione ossea e trasforma le conversazioni in una memoria interrogabile, con modalità a domanda esplicita e una modalità che inferisce il bisogno dal contesto. Con 20 partecipanti ha ridotto il tempo di interazione e aumentato la fiducia nel ricordo, mantenendo la qualità della conversazione ([pagina del progetto](https://www.media.mit.edu/projects/memoro/overview/)).
- **Memoro 2** ([arXiv:2611.41402](https://arxiv.org/abs/2611.41402), 30 novembre 2026, accettato a IUI '27). Prova di 10 giorni con 10 persone tra 60 e 86 anni: richiamo delle conversazioni passate, promemoria, riassunti di fine giornata. I partecipanti volevano una cattura continua ma controllabile sul momento.
- ⚠ **Non verificato:** i dettagli tecnici riportati dalla prima raccolta (VAD sul telefono, invio dell'audio a un server, modello linguistico cloud) non sono nell'abstract. Il testo completo non è stato leggibile durante la verifica.

**Rispetto a Eco Mnemonico:** stessa idea di consegna discreta nell'orecchio per persone anziane. Ma Memoro è una memoria delle conversazioni: le registra e risponde con un modello linguistico. Non rileva il blocco della parola. Eco Mnemonico non conserva niente.

### Aphasia-GPT · BYU ✓

Bailey, D. J. et al. (2024). *Generative AI Applied to AAC for Aphasia: A Pilot Study of Aphasia-GPT*. Aphasiology. [DOI 10.1080/02687038.2024.2445663](https://doi.org/10.1080/02687038.2024.2445663). Studio pilota con tre persone con afasia moderata. Secondo gli autori, nella forma attuale lo strumento funziona meglio come aiuto alla costruzione di frasi per l'afasia non fluente. Va migliorato su parlato meno intelligibile e su una gamma più ampia di situazioni ([pagina](https://scholarsarchive.byu.edu/facpub/8764/)).

⚠ La prima raccolta attribuiva allo studio esempi di suggerimenti fuorvianti del modello. La pagina dell'articolo non lo conferma: serve leggere il testo completo prima di citarlo.

### Naming Therapy · Tactus Therapy ✓

App commerciale per l'anomia, con una gerarchia di sei indizi dal meno al più aiutante: definizione, prima lettera e lunghezza, parola scritta, frase da completare, primo suono, parola intera. Permette di aggiungere immagini personali con i propri indizi. È pensata per esercizi di denominazione su figura, non per la conversazione ([Tactus Therapy](https://tactustherapy.com/cueing-hierarchy-word-finding-aphasia/)).

**Rispetto a Eco Mnemonico:** è la conferma clinica che una scala di indizi graduati funziona come strumento. Eco Mnemonico porta la stessa logica dentro la conversazione, in automatico.

### SpeechVive ✓

Dispositivo auricolare per persone con Parkinson. Un accelerometro rileva quando la persona parla e l'auricolare diffonde un brusio di voci, che provoca l'effetto Lombard: si parla più forte. Domanda di brevetto [US20140330557A1](https://patents.google.com/patent/US20140330557A1/en), concessa come US9532897B2 e indicata come attiva ([Google Patents](https://patents.google.com/patent/US20140330557A1/en)).

**Rispetto a Eco Mnemonico:** precedente importante per l'accettabilità di un auricolare che interviene in tempo reale durante la conversazione nel Parkinson. Agisce sul volume della voce, non sul recupero delle parole.

## Altri prototipi

- **listen.me** (nwHacks, 2026) ✓: assistente per l'anomia che aiuta a trovare le parole durante la conversazione, con Gemini via API ([repo](https://github.com/Bardia-Masudy/nwHacks-listen.me)). Nessuna licenza dichiarata.
- **Design Probes for AI-Driven AAC** (Mao, Lee, Faroqi-Shah, Valencia, 2025) ✓: quattro prototipi provati con undici persone con afasia; l'IA in tempo reale è risultata utile sia nelle conversazioni sia nella loro preparazione, con occasionali discrepanze rispetto all'intenzione dell'utente ([arXiv:2504.09435](https://arxiv.org/abs/2504.09435)).

## Componenti riutilizzabili

| Progetto | A cosa serve | Licenza | Uso possibile |
| --- | --- | --- | --- |
| [CrisperWhisper](https://github.com/nyrahealth/CrisperWhisper) ✓ | Trascrizione verbatim con riempitivi e ripetizioni, timestamp per parola | Codice MIT; **pesi non commerciali** (Nyra Health Non-Commercial Research License) | Riferimento di metodo e confronto in ricerca. I pesi non si possono rilasciare in un prodotto aperto |
| [VoiceActivityProjection](https://github.com/ErikEkstedt/VoiceActivityProjection) ✓ | Previsione del cambio di turno da audio stereo (un canale per parlante) | MIT | Distinguere la pausa di esitazione dalla cessione del turno (H-15). Addestrato su corpora inglesi non pubblici; nessun dato di latenza su CPU |

## Un problema che riguarda direttamente il rilevatore ✓

Whisper tende a **omettere i riempitivi** («ehm», «uhm») e le ripetizioni. Lo dice la stessa guida di OpenAI sui prompt, citata in una [discussione del repository](https://github.com/openai/whisper/discussions/1174). I rimedi proposti, come mettere riempitivi nel prompt, hanno dato risultati incostanti, e funzionano meglio sui modelli più piccoli.

**Conseguenza:** le regole lessicali del rilevatore v3 che cercano riempitivi finali («eh», «insomma») possono non vedere mai quei riempitivi, se la trascrizione li cancella. Servono tre cose: misurare il comportamento di whisper.cpp sull'italiano, provare il prompt con riempitivi, e affidarsi di più ai segnali acustici (VAD e tempi) che non passano dalla trascrizione (H-14).

## Brevetti segnalati

*Segnalazione tecnica, non parere sulla libertà di attuazione. Gli stati legali sono quelli indicati da Google Patents, che li presenta come ipotesi.*

| Documento | Titolare | Stato indicato | Contenuto | Rilevanza |
| --- | --- | --- | --- | --- |
| [US20140330557A1](https://patents.google.com/patent/US20140330557A1/en) / US9532897B2 | SpeechVive | Attivo | Auricolare che induce l'effetto Lombard nel Parkinson | Precedente per l'auricolare in tempo reale; meccanismo diverso |
| [US12756781B1](https://patents.google.com/patent/US12756781B1/en) | RapidSOS | Attivo (concesso il 6/10/2026) | Assistente vocale per chiamate di emergenza; la descrizione parla di rilevare esitazioni e difficoltà nel trovare le parole e di adattare le domande | Rilevamento dell'anomia in tempo reale, ma in un altro contesto. Non abbiamo verificato se le rivendicazioni lo coprono |
| [US10916245B2](https://patents.google.com/patent/US10916245B2/en) | IBM | Attivo | Apparecchio acustico che analizza l'audio e compie azioni (volume, filtri, allarmi, trascrizione, avvisi su conversazioni vicine) | Bassa: non parla di memoria né di ricerca della parola |
| [EP3906467A1](https://patents.google.com/patent/EP3906467A1/en) | Starkey | Cessato | Assistente IA locale su auricolare, con invio in rete delle richieste non gestite localmente | Architettura locale su auricolare; nessun riferimento al blocco della parola |
| [US11395076B2](https://patents.google.com/patent/US11395076B2/en) | Starkey | Attivo | Monitoraggio della salute con auricolari e accessori (custodie, streamer) che si dividono l'elaborazione | Bassa |
| [US7676372B1](https://patents.google.com/patent/US7676372B1/en) | GM&M | Scaduto (indicato) | Apparecchio che riconosce il parlato e lo trasforma in una forma più comprensibile, verso orecchio e display | Precedente storico del concetto di protesi del parlato |

✗ **Scartato:** CA3134521A1, presentato nella prima raccolta come terapia per la ricerca delle parole. Riguarda invece terapie digitali personalizzate per autismo, ADHD e ritardi del linguaggio, e non parla di ricerca della parola ([Google Patents](https://patents.google.com/patent/CA3134521A1/en)).

## Ricerca italiana da conoscere

- **OPLON, Università di Bologna** (Calzà, Gagliardi, Tamburini e altri): analisi automatica del parlato spontaneo italiano per l'MCI ([Beltrami et al., LREC 2016](https://aclanthology.org/L16-1331/)). Già citato in [`04-dataset-italiani.md`](04-dataset-italiani.md).
- **Albertin e Martinelli** (CLiC-it 2024) ✓: uso dei coesivi nella demenza in un corpus italiano di parlato semi-spontaneo di anziani ([ACL Anthology](https://aclanthology.org/2024.clicit-1.3/)). ⚠ La prima raccolta diceva che trattava anomia e parola sulla punta della lingua; l'abstract non ne parla.

## Voci non verificate

Restano da controllare prima di citarle:

- un accordo tra valutatori umani "moderato" (ICC 0,55) sulle difficoltà di ricerca della parola, attribuito a Heitz et al. ([arXiv:2412.15772](https://arxiv.org/abs/2412.15772)). L'abstract non lo riporta;
- i dettagli tecnici di Memoro 2;
- le analisi 2026 sul ritiro del consenso nei modelli di IA sanitaria citate nella prima raccolta.

## Cosa significa per il progetto

1. **Il rilevatore non è la novità.** Echo ne ha uno simile, con un canale acustico più ricco. Da Echo prendiamo l'idea di cercare anche disfluenze e prolungamenti (H-14), citandolo.
2. **La novità sta nella risposta e nel modo.** Indizio minimo, parola intera solo dal vocabolario personale, niente conservato, tutto sul telefono, italiano, consenso revocabile anche sui modelli. Nella ricerca non abbiamo trovato altri sistemi che lo facciano.
3. **Echo e Aphasia-GPT usano modelli che indovinano la parola.** È esattamente il rischio che [ADR-0005](../docs/decisioni/ADR-0005-indizio-minimo-e-vocabolario-personale.md) vuole evitare. Un confronto sistematico tra i due approcci sarebbe un contributo di ricerca a sé.
4. **Con chi parlare:** il gruppo di Bologna (OPLON), il gruppo di Napoli (FRA, CIPP-ma), MIT Media Lab Fluid Interfaces (Memoro), KTH (VAP).
