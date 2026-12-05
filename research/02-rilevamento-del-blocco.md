# 02 · Rilevamento del blocco

## Il problema

Distinguere, mentre la conversazione avviene, una pausa naturale da un blocco nella ricerca della parola. Errore di un tipo: l'app interviene quando non serve, ed è fastidiosa. Errore dell'altro tipo: tace quando servirebbe, ed è inutile. Il primo errore è più grave, perché porta a spegnere l'app.

## Versioni

### v0 · solo l'ultima parola ✗

Blocco se la pausa supera una soglia e l'ultima parola è in un elenco di parole "sospese". Troppo fragile: una sola parola trascritta male cambia la decisione.

### v2 · buffer di 8 parole e tre regole ⚠

Soglia di pausa naturale a 0,8 s, buffer delle ultime 8 parole, tre regole:

1. l'ultima parola è una congiunzione o un riempitivo («e», «ma», «allora», «insomma», «boh») → blocco;
2. nessun verbo tra le ultime parole (almeno 3) → blocco;
3. riempitivo e pausa oltre 1,2 s → blocco.

Su 8 scenari sintetici di parlato anziano italiano ha dato il risultato atteso in tutti e 8. È un segnale che la logica regge sui casi base, **non una validazione**.

Problemi trovati alla revisione:

- la regola 2 dipendeva da un elenco di 8 verbi; mancavano verbi comunissimi («prendo», «vengo», «stavo», «devo»), quindi frasi complete sarebbero state segnalate come blocchi;
- nel caso «il dottore ha detto che devo prendere… la», il rilevamento era corretto, ma l'indizio giusto («la medicina») non può venire dal rilevatore: serve guardare tutta la frase.

### v3 · ibrida neurale e lessicale ✓ (adottata)

Aggiunge la probabilità di voce di Silero VAD e organizza la decisione in fasce di silenzio ([ADR-0004](../docs/decisioni/ADR-0004-rilevatore-ibrido.md)). Rispetto alla bozza di marzo, la versione di riferimento in [`reference/`](../reference/):

- **toglie** la regola "nessun verbo" (⚠ correzione);
- la sostituisce con le **parole funzionali finali**: articoli, preposizioni semplici e articolate, congiunzioni, riempitivi;
- aggiunge le **espressioni di ricerca** («come si chiama», «non mi viene»), che fanno scattare il blocco già nella fascia media;
- gestisce gli articoli elisi isolati («dall'»), che la trascrizione può produrre;
- esclude dall'elenco parole che chiudono spesso frasi complete («anche», «ecco», «cosa»).

Problemi già noti della bozza di marzo, ora risolti o aperti:

| Problema | Stato |
| --- | --- |
| Nome del tensore di output di Silero Core ML scritto a mano (`"output"`) | Aperto: va letto dal modello convertito (ADR-0003) |
| Incompletezza dedotta dalla mancanza del punto finale | Risolto: Whisper punteggia male il parlato anziano, quindi si usano le parole e le pause |
| Soglia 0,45 non calibrata | Aperto (H-02) |
| Repository della comunità con Silero già in Core ML non verificato | Aperto: si preferisce convertire dal modello ufficiale |

## Scenari

Gli scenari sintetici sono in [`reference/tests/scenarios.json`](../reference/tests/scenarios.json): gli 8 del test di marzo più 9 nuovi. Due sono annotati come discutibili:

- **v2-03**, una domanda di conferma («…vero?»): il test di marzo la segnava come blocco. La v3 no, perché la domanda passa il turno all'interlocutore.
- **v3-05**, una frase completa con VAD a 0,4 dopo 1,8 s: la v3 segnala un blocco, quasi certamente a torto. La regola "voce interrotta di recente" va ripensata con dati reali.

## Cosa serve per andare avanti

1. **Dati reali**: parlato di persone anziane, con Parkinson o MCI, con annotazione delle pause e dei momenti di ricerca della parola. Corpus candidati in [`04-dataset-italiani.md`](04-dataset-italiani.md).
2. **Metrica**: precisione (quanti interventi erano davvero blocchi) prima del richiamo, perché i falsi positivi portano a spegnere l'app.
3. **Riconoscimento del parlante**: senza, il rilevatore reagisce anche alle pause dell'interlocutore (R3, H-04).
4. **Riempitivi che la trascrizione cancella.** Whisper tende a omettere «ehm» e simili, quindi le regole sui riempitivi possono non scattare mai (H-14). Un prototipo pubblico (Echo) affianca alla trascrizione un canale acustico per disfluenze e prolungamenti: vedi [`07-lavori-correlati.md`](07-lavori-correlati.md).
5. **Indizi acustici oltre al silenzio**: allungamenti di sillaba, riempitivi non trascritti, intonazione sospesa. Le feature eGeMAPS (openSMILE) sono lo standard per questo tipo di analisi.
