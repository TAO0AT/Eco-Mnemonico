# 02 · Architettura

## Vincoli

| Vincolo | Valore obiettivo | Perché |
| --- | --- | --- |
| Rete | Nessuna chiamata per voce, testo o telemetria | Privacy e uso in strutture sanitarie |
| Latenza dal blocco all'indizio | Entro ~1,5 s dall'inizio del silenzio | Oltre, l'interlocutore interviene da solo (ipotesi H-03) |
| Memoria dei modelli | < 500 MB di RAM in esecuzione | Convivere con le altre app su un iPhone non recente |
| Spazio su disco | < 200 MB per l'app con i modelli vocali | Installabile senza attrito |
| Persistenza | Nessun audio salvato; testo solo in buffer volatile | Minimizzazione dei dati (GDPR art. 5) |

I valori di latenza e memoria sono **obiettivi**, non misure. Le misure reali su iPhone sono il primo lavoro da fare ([`03-stato-del-progetto.md`](03-stato-del-progetto.md)).

## Pipeline

```mermaid
sequenceDiagram
    participant Mic as Microfono (16 kHz)
    participant VAD as Silero VAD
    participant STT as whisper.cpp
    participant Buf as Buffer volatile
    participant Det as Rilevatore di blocco
    participant Cue as Selettore indizio
    participant Out as Cuffia / vibrazione

    Mic->>VAD: blocchi da 512 campioni
    VAD->>STT: segmenti con voce
    VAD->>Det: probabilità di voce, durata del silenzio
    STT->>Buf: parole con timestamp
    Buf->>Det: ultime 10 parole
    Det->>Cue: blocco rilevato (con livello di confidenza)
    Buf->>Cue: ultima frase
    Cue->>Out: indizio di livello 1
    Note over Det,Cue: se il silenzio continua, si sale di livello
    Cue->>Out: indizio di livello 2, 3, 4
```

### 1. Acquisizione e VAD

- `AVAudioEngine`, buffer circolare di 10 s, ricampionamento 48 kHz → 16 kHz.
- **Silero VAD** (licenza MIT, ~2 MB) sui blocchi da 512 campioni restituisce la probabilità di voce. Serve sia per non trascrivere il silenzio sia come segnale per il rilevatore.

### 2. Trascrizione

- **whisper.cpp** con encoder Core ML (Neural Engine) e decoder su CPU/Metal.
- Modello di partenza: Whisper *base* o *small* multilingue, quantizzato. La scelta si fa dopo le misure su iPhone e su parlato anziano italiano (H-01).
- Si usano i timestamp a livello di token (`whisper_full_get_token_data`, con tempi in centisecondi) per sapere quando finisce l'ultima parola.

### 3. Buffer volatile

- Ultime 10 parole per il rilevatore, ultimi 5–10 minuti di testo per gli indizi di livello 1.
- Solo in RAM. Alla chiusura della sessione viene azzerato.
- **Punteggiatura dalle pause**: virgola sotto 0,5 s, punto tra 0,5 e 2 s, puntini sopra 2 s. Whisper sul parlato anziano mette la punteggiatura in modo poco affidabile, e le pause sono un segnale più stabile.

### 4. Rilevatore di blocco (v3, ibrido)

Combina tre segnali:

- **durata del silenzio** dopo l'ultima parola;
- **probabilità di voce** del VAD (se è alta, la persona sta ancora parlando o sta per farlo);
- **incompletezza lessicale**: la frase finisce con un articolo, una preposizione, una congiunzione o un riempitivo («la», «di», «e», «allora», «insomma»), oppure contiene un'espressione di ricerca («come si chiama», «non mi viene»).

Le fasce di silenzio:

| Silenzio | Decisione |
| --- | --- |
| < 0,8 s | Mai blocco: è una pausa naturale |
| 0,8–1,5 s | Blocco solo se la frase è incompleta **e** il VAD non sente voce, oppure se c'è un'espressione di ricerca |
| > 1,5 s | Blocco se la frase è incompleta, oppure se il VAD aveva sentito voce di recente (la frase è stata interrotta) |

**Le soglie (0,8 s, 1,5 s, 0,45, 0,75, 0,25) non sono calibrate.** Vengono da ragionamento e da scenari sintetici, e vanno calibrate su parlato reale (H-02). L'implementazione di riferimento è in [`reference/eco_mnemonico/detector.py`](../reference/eco_mnemonico/detector.py); la storia delle versioni è in [`research/02-rilevamento-del-blocco.md`](../research/02-rilevamento-del-blocco.md).

### 5. Selettore dell'indizio

Una scala a quattro livelli, salita solo se il blocco continua:

1. **Eco** dell'ultimo frammento di frase detto dalla persona.
2. **Categoria** della parola probabile («il vicino», «la medicina»).
3. **Suono iniziale** («Ma…»).
4. **Parola intera**, solo se presente nel vocabolario personale.

Per i livelli 2–4 serve un candidato. Nella prima versione il candidato viene solo dal vocabolario personale, cercato tramite il contesto delle ultime frasi. Un piccolo modello linguistico locale (1–2 miliardi di parametri, via llama.cpp) potrà proporre la **categoria** quando il vocabolario non basta, mai la parola intera (H-05, [ADR-0005](decisioni/ADR-0005-indizio-minimo-e-vocabolario-personale.md)).

### 6. Restituzione

- Sintesi vocale di sistema in cuffia, a volume basso, oppure vibrazione dal satellite indossabile.
- Tipo di indizio, voce, volume e ritardi si configurano con la persona e il terapista.

## Attivazione

Un ascolto sempre acceso consuma batteria e mette a disagio chi è intorno. L'attivazione è esplicita (un gesto sul telefono o sull'indossabile), con possibili scorciatoie contestuali: collegamento di una cuffia specifica, luoghi abituali. Le scorciatoie automatiche sono un'ipotesi da discutere con gli utenti (H-08).

## Fine-tuning locale

I modelli sono abbastanza piccoli da essere adattati su una sola workstation in possesso del progetto, senza spostare le registrazioni dei partecipanti altrove. È questo che rende applicabile il ritiro del consenso: il fine-tuning si rifà dal modello base pubblico senza i dati di chi si è ritirato ([ADR-0006](decisioni/ADR-0006-consenso-revocabile.md)).
