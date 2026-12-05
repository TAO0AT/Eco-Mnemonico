# Decisioni di architettura (ADR)

Ogni decisione importante ha un file con contesto, decisione e conseguenze. Una decisione non si cancella: se cambia, se ne scrive una nuova che la sostituisce.

| ADR | Decisione | Stato |
| --- | --- | --- |
| [0001](ADR-0001-tutto-sul-dispositivo.md) | Tutto sul dispositivo, nessuna chiamata cloud | Accettata |
| [0002](ADR-0002-benessere-non-diagnosi.md) | Ausilio di benessere, non strumento diagnostico | Accettata |
| [0003](ADR-0003-whisper-cpp-e-silero.md) | whisper.cpp con Core ML per la trascrizione, Silero per il VAD | Accettata, versioni da riverificare |
| [0004](ADR-0004-rilevatore-ibrido.md) | Rilevatore di blocco ibrido neurale + lessicale | Accettata, soglie da calibrare |
| [0005](ADR-0005-indizio-minimo-e-vocabolario-personale.md) | Scala di indizi minimi; parola intera solo dal vocabolario personale | Accettata |
| [0006](ADR-0006-consenso-revocabile.md) | Consenso revocabile anche sui modelli addestrati | Accettata |
| [0007](ADR-0007-indossabile-satellite.md) | L'indossabile è un satellite senza modelli | Accettata, sostituisce il "Guscio" del 2026 |
| [0008](ADR-0008-modello-linguistico.md) | Modello linguistico locale con licenza aperta, ruolo limitato | Proposta |
