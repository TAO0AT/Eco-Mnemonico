# Implementazione di riferimento

Specifica eseguibile, in Python puro e senza dipendenze, di due componenti di Eco Mnemonico:

- [`eco_mnemonico/detector.py`](eco_mnemonico/detector.py): **rilevatore di blocco v3**, che unisce durata del silenzio, probabilità di voce del VAD e incompletezza lessicale ([ADR-0004](../docs/decisioni/ADR-0004-rilevatore-ibrido.md));
- [`eco_mnemonico/cues.py`](eco_mnemonico/cues.py): **scala degli indizi** a quattro livelli: eco, categoria, suono iniziale, parola dal vocabolario personale ([ADR-0005](../docs/decisioni/ADR-0005-indizio-minimo-e-vocabolario-personale.md)).

C'è anche [`punctuation.py`](eco_mnemonico/punctuation.py), che ricostruisce la punteggiatura dalle pause.

## Cosa non è

- Non elabora audio. Riceve parole, durata del silenzio e probabilità di voce già calcolate. Nell'app vengono da whisper.cpp e Silero VAD.
- Non è calibrato. Le soglie sono punti di partenza ragionati.
- Non è validato su parlato reale. Gli scenari di test sono **sintetici**, scritti a mano ([`tests/scenarios.json`](tests/scenarios.json)).

Serve a fissare il comportamento atteso. La versione Swift per iOS dovrà superare gli stessi scenari.

## Uso

```bash
python -m unittest discover -s tests -v   # 11 test, Python >= 3.10
python -m eco_mnemonico.demo              # un blocco simulato, secondo per secondo
```

Output della demo, abbreviato:

```
Detto: stamattina al mercato ho incontrato come si chiama il

silenzio 0.5 s  natural  pause shorter than natural_pause_s
silenzio 1.0 s  freeze   incomplete utterance, quiet
                 -> indizio livello 1: «…mercato ho incontrato il…»
silenzio 2.5 s  freeze   long pause, incomplete utterance
                 -> indizio livello 2: «il vicino»
silenzio 4.0 s  freeze   long pause, incomplete utterance
                 -> indizio livello 3: «Ma…»
silenzio 5.5 s  freeze   long pause, incomplete utterance
                 -> indizio livello 4: «Mario»
```

## Scenari con una nota

Due scenari sono lì apposta per mostrare dove la v3 è discutibile:

- **v2-03** («fa freddo oggi vero», 1,8 s): il test di marzo lo segnava come blocco, la v3 no. Una domanda di conferma passa il turno all'interlocutore.
- **v3-05** («abbiamo mangiato proprio bene», 1,8 s, VAD 0,4): la v3 segnala un blocco, quasi certamente a torto. È il motivo per cui le soglie vanno calibrate su parlato reale.

## Aggiungere scenari

Aggiungi una voce a `tests/scenarios.json` con `id`, `words`, `silence_s`, `speech_prob` (o `null`), `expected` e una `note` che spiega perché. **Solo frasi inventate**: mai parlato o trascrizioni di persone reali ([politica sui dati](../docs/07-dati.md)).
