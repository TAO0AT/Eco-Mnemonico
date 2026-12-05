# ADR-0008 · Modello linguistico locale

**Stato:** proposta

## Contesto

La ricerca di marzo 2026 aveva scelto Llama 3.2 1B (quantizzato Q4_K_M, ~0,8 GB) via llama.cpp. Llama 3.2 è distribuito con la Llama 3.2 Community License, una licenza commerciale personalizzata con una policy d'uso accettabile e un tetto di 700 milioni di utenti mensili. Non è una licenza open source approvata da OSI, quindi non soddisfa il criterio del progetto (MIT, Apache-2.0 o equivalenti).

Con [ADR-0005](ADR-0005-indizio-minimo-e-vocabolario-personale.md) il ruolo del modello linguistico si è ridotto: propone al massimo una categoria, e il livello 1 non ne ha bisogno.

## Proposta

- Rinviare il modello linguistico a dopo la pipeline con indizi di livello 1 e vocabolario personale.
- Valutare modelli piccoli con licenza Apache-2.0, per esempio Qwen3 0,6B o 1,7B, eseguiti con llama.cpp.
- Criteri: qualità sulla proposta di categoria in italiano, memoria, latenza su iPhone, licenza dei pesi verificata sulla model card ufficiale.

## Da decidere

- Se un modello da meno di 1 miliardo di parametri basta per la sola categoria (H-05).
- Se conviene una classificazione più semplice (embedding e vocabolario personale) al posto di un modello generativo.
