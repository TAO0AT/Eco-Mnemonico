# 05 · Rischi

| # | Rischio | Gravità | Mitigazione |
| --- | --- | --- | --- |
| R1 | **L'indizio arriva mentre la persona sta per rispondere** e la disturba invece di aiutarla | Alta | Rilevatore che usa anche la probabilità di voce del VAD; ritardi configurabili; scala che parte dall'indizio più leggero; co-progettazione |
| R2 | **Il rilevatore confonde pause naturali con blocchi** (falsi positivi) e diventa fastidioso | Alta | Fascia sotto 0,8 s esclusa; soglie calibrate su parlato reale; possibilità di disattivare con un gesto |
| R3 | **Chi parla?** Il sistema reagisce alle pause dell'interlocutore invece che a quelle dell'utente | Alta | Iscrizione vocale iniziale e riconoscimento leggero del parlante (modello piccolo). Da progettare; aggiunge attrito all'avvio (H-04) |
| R4 | **Whisper trascrive male il parlato anziano o disartrico, e cancella i riempitivi** che il rilevatore usa come segnale | Alta | Misura dell'errore su corpus italiani di parlato anziano; prova del prompt con riempitivi; fine-tuning locale; canale acustico che non passa dalla trascrizione (H-14) |
| R5 | **Batteria e temperatura**: VAD, trascrizione e modello linguistico insieme scaldano il telefono | Media | Attivazione esplicita, niente ascolto continuo; trascrizione solo sui segmenti con voce; modello linguistico solo su richiesta, non a ogni frase |
| R6 | **Il modello linguistico suggerisce una parola sbagliata** (un nome inventato) | Alta | La parola intera arriva solo dal vocabolario personale ([ADR-0005](decisioni/ADR-0005-indizio-minimo-e-vocabolario-personale.md)) |
| R7 | **Deriva verso il dispositivo medico**: un'affermazione diagnostica o terapeutica porterebbe il software sotto MDR | Alta | Scopo dichiarato di benessere; nessun punteggio clinico; revisione regolatoria prima di ogni rilascio ([`06-regolatorio-e-privacy.md`](06-regolatorio-e-privacy.md)) |
| R8 | **Registrare la voce di chi è presente** senza il suo consenso | Alta | Nessun audio salvato; buffer di testo volatile; attivazione visibile; indicazioni d'uso chiare (vedi [`06`](06-regolatorio-e-privacy.md)) |
| R9 | **Licenze dei modelli** incompatibili con un rilascio aperto | Media | Preferenza per MIT e Apache-2.0; Llama 3.2 non soddisfa il criterio ([`research/03-stack-on-device.md`](../research/03-stack-on-device.md)) |
| R10 | **Capacità di consenso**: alcune persone con decadimento cognitivo possono non essere in grado di dare o revocare un consenso informato | Alta | Coinvolgimento solo di persone con MCI lieve o Parkinson senza demenza nella ricerca; protocollo approvato da un comitato etico; caregiver coinvolto |
| R11 | **Progetto con un solo sviluppatore** | Media | Tutto documentato e pubblico; specifica eseguibile in `reference/`; ricerca di collaboratori |
| R12 | **Freezing della marcia** (modulo futuro): un indizio sbagliato durante il cammino può causare una caduta | Alta | Escluso dalle prime fasi. Da affrontare solo con un sensore indossabile dedicato e una valutazione regolatoria separata |
