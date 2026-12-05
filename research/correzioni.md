# Correzioni

Gli errori trovati nei documenti del progetto e come sono stati corretti. Li teniamo perché mostrano dove un lavoro di ricerca fatto anche con strumenti generativi tende a sbagliare.

| Data | Cosa si affermava | Cosa è vero | Come l'abbiamo scoperto |
| --- | --- | --- | --- |
| mar 2026 | `whisper_full_get_word` per i tempi delle parole | Non esiste. Si usa `whisper_full_get_token_data` (tempi in centisecondi, `int64_t`) | Lettura dell'header di whisper.cpp |
| mar 2026 | Nomi alternativi per le API di caricamento e decodifica di llama.cpp | Le API sono `llama_model_load_from_file`, `llama_new_context_with_model`, `llama_decode`, da ricontrollare sulla release usata | Lettura dell'header di llama.cpp |
| mar 2026 | `compute_units = ALL` anche per il modello linguistico | Riguarda solo il modello Core ML di Whisper. Il modello linguistico usa Metal: il Neural Engine non gestisce la cache dinamica | Documentazione di llama.cpp e Core ML |
| mar 2026 | Entitlement `com.apple.developer.usb-accessory` necessario | Non serve e non va incluso | Revisione della bozza |
| mar 2026 | Nome del tensore di output di Silero in Core ML: `"output"` | Dipende dall'esportazione: va letto dal modello convertito | Revisione della bozza |
| mar 2026 | Codice Swift "pronto per la produzione" per la pipeline completa | Scheletri vuoti senza inferenza né misure | Revisione della bozza |
| mar 2026 | 12 "esempi reali" di parlato anziano tratti da dataset pubblici | Frasi non tracciabili a nessuna fonte; trattate come sintetiche | Ricerca delle fonti |
| mar 2026 | Regola del rilevatore v2: "nessun verbo nelle ultime parole → blocco" | Con un elenco di 8 verbi produce falsi positivi su frasi complete. Tolta nella v3 | Analisi degli scenari |
| mar 2026 | "55 milioni di persone con MCI in Europa" | 55 milioni è la stima delle persone con **demenza nel mondo**. Ordine di grandezza per l'MCI nell'UE: 15–20 milioni (stima, H-12) | Verifica delle fonti, dic 2026 |
| mar 2026 | Fondamento teorico: "Tulving, 1974" | La dimostrazione sperimentale più diretta è Tulving e Pearlstone (1966) | Verifica delle fonti, dic 2026 |
| mar 2026 | Llama 3.2 1B come modello linguistico | Licenza Llama Community, non open source: non soddisfa i criteri del progetto | Verifica della licenza, dic 2026 |
| mar 2026 | Guscio hardware che esegue tutta la pipeline | Poco realistico per peso, batteria, calore e costi. Sostituito dal satellite (ADR-0007) | Revisione dell'architettura, dic 2026 |
| mar 2026 | Il modello linguistico estrae tre parole-chiave e le sussurra | Rischio di indizi sbagliati sui nomi propri. Sostituito dalla scala di indizi con vocabolario personale (ADR-0005) | Revisione del progetto, dic 2026 |
| dic 2026 | Test v2 «…vero?» con 1,8 s di pausa → blocco | Una domanda di conferma passa il turno: la v3 non interviene. Da confermare con i logopedisti | Revisione degli scenari |
