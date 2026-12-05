# 03 · Stack on-device

Criteri di selezione per ogni componente:

1. licenza compatibile con un rilascio aperto (MIT, Apache-2.0 o equivalenti);
2. nessuna chiamata cloud;
3. esecuzione reale su iOS (Core ML, Metal o CPU ARM64);
4. supporto all'italiano;
5. ingombro: < 200 MB su disco per i modelli vocali, < 500 MB di RAM in esecuzione.

I criteri 1 e 2 sono eliminatori.

## Riepilogo

| Componente | Scelta | Licenza | Stato |
| --- | --- | --- | --- |
| Trascrizione | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) + Core ML | MIT | ✓ scelto; versioni da riverificare |
| VAD | [Silero VAD](https://github.com/snakers4/silero-vad) | MIT | ✓ scelto |
| Modello linguistico | Llama 3.2 1B | Llama 3.2 Community License | ✗ non soddisfa il criterio 1 |
| Modello linguistico (alternativa) | Qwen3 0,6B / 1,7B via llama.cpp | Apache-2.0 | H-05, da valutare |
| Runtime LLM | [llama.cpp](https://github.com/ggml-org/llama.cpp), XCFramework ufficiale | MIT | ✓ |
| Feature acustiche | openSMILE, set eGeMAPS | da verificare per l'uso nel progetto | Ricerca, non nell'app |

## whisper.cpp ✓

- Ricerca di marzo 2026 verificata sulla release v1.8.3 (commit `30c5194`). Da allora il progetto ha rilasciato la serie 1.9.x ([release](https://github.com/ggml-org/whisper.cpp/releases)). **Le note sotto vanno riverificate sulla release usata.**
- L'encoder si converte in Core ML con lo script `models/convert-whisper-to-coreml.py` e si compila con `-DWHISPER_COREML=1` ([README](https://github.com/ggml-org/whisper.cpp)).
- Note dalla ricerca di marzo:
  - la conversione richiedeva NumPy < 2.0 e una versione fissata di PyTorch;
  - `WHISPER_COREML_ALLOW_FALLBACK` permette di tornare alla CPU se il modello Core ML manca;
  - il primo caricamento Core ML è lento e va fatto all'avvio dell'app;
  - i tempi delle parole si leggono con `whisper_full_get_token_data` (struct con tempi in centisecondi, `int64_t`). ⚠ `whisper_full_get_word` **non esiste**: era un'API inventata in bozze generate da modelli.
- `compute_units = ALL` riguarda il modello Core ML di Whisper, non il modello linguistico.

## Silero VAD ✓

- Licenza MIT ([LICENSE ufficiale](https://github.com/snakers4/silero-vad/blob/master/LICENSE)). Alcune pagine di pacchetti e mirror mostrano badge con licenze diverse: fa fede il file LICENSE del repository ufficiale.
- ~2 MB, blocchi da 512 campioni a 16 kHz, uscita: probabilità di voce per blocco. Il modello ha uno stato interno (LSTM) che va azzerato a ogni nuovo flusso ([nota su un mirror ONNX](https://huggingface.co/bitsydarel/silero-vad-onnx)).
- ⚠ Per iOS: convertire dal modello ufficiale e **leggere i nomi reali dei tensori** dal modello convertito. Il repository della comunità con una versione Core ML già pronta non è verificato.

## Modello linguistico ⚠

La scelta di marzo era Llama 3.2 1B Instruct, quantizzato Q4_K_M (~0,8 GB), via llama.cpp con backend Metal. Due correzioni:

1. **Licenza.** Llama 3.2 è distribuito con la Llama 3.2 Community License, una licenza commerciale personalizzata ([model card](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct)), con policy d'uso e tetto di 700 milioni di utenti mensili. Non è una licenza open source: non soddisfa il criterio 1.
2. **Ruolo.** Con la scala degli indizi ([ADR-0005](../docs/decisioni/ADR-0005-indizio-minimo-e-vocabolario-personale.md)) il modello serve al massimo a proporre una categoria. Il livello 1 non lo richiede.

Alternative con licenza Apache-2.0: Qwen3 0,6B ([model card](https://huggingface.co/Qwen/Qwen3-0.6B)) e 1,7B. Vanno valutate sulla proposta di categoria in italiano ([ADR-0008](../docs/decisioni/ADR-0008-modello-linguistico.md), H-05).

Note su llama.cpp dalla ricerca di marzo:

- ⚠ le API reali sono `llama_model_load_from_file`, `llama_new_context_with_model` e `llama_decode`: varianti con nomi diversi, comparse in bozze generate, non esistono. I nomi cambiano tra release: vanno controllati sull'header della versione usata;
- il Neural Engine non si usa per il modello linguistico, perché la cache chiave-valore è dinamica: si usa Metal.

## Errori da non ripetere

- L'entitlement `com.apple.developer.usb-accessory`, comparso in una bozza, **non** serve e non va incluso.
- Il codice "pronto per la produzione" prodotto da modelli generativi conteneva API inventate e scheletri vuoti presentati come funzionanti. Ogni chiamata va verificata sull'header o sul codice sorgente della versione usata.
