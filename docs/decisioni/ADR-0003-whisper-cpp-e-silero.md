# ADR-0003 · whisper.cpp con Core ML e Silero VAD

**Stato:** accettata. Le versioni vanno riverificate al momento dell'integrazione.

## Contesto

Servono una trascrizione italiana on-device su iPhone e un VAD leggero, entrambi con licenza aperta.

## Decisione

- **Trascrizione:** [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (MIT), encoder Whisper convertito in Core ML per il Neural Engine. La ricerca di marzo 2026 era stata verificata sulla v1.8.3. Il progetto ha poi rilasciato la serie 1.9.x, quindi le note di integrazione vanno riverificate.
- **VAD:** [Silero VAD](https://github.com/snakers4/silero-vad) (MIT, ~2 MB, blocchi da 512 campioni a 16 kHz).

## Note verificate durante la ricerca

- L'API per i tempi delle parole è `whisper_full_get_token_data`, che restituisce i tempi in centisecondi (`int64_t`). Una funzione `whisper_full_get_word`, comparsa in bozze generate da altri modelli, **non esiste**.
- La conversione Core ML richiedeva versioni fissate di NumPy (< 2.0) e PyTorch. Con `WHISPER_COREML_ALLOW_FALLBACK` si torna alla CPU se il modello Core ML manca. Il primo caricamento Core ML è lento: va riscaldato all'avvio.
- Il nome dei tensori di output di un Silero convertito in Core ML dipende dall'esportazione. Va **letto dal modello**, non assunto.

## Conseguenze

- Il modello Whisper (base o small) si sceglie dopo le misure su iPhone e su parlato anziano italiano (H-01).
- Il repository della comunità con Silero già convertito in Core ML, individuato a marzo, non è verificato. Si preferisce convertire dal modello ufficiale.
