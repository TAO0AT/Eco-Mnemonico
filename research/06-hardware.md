# 06 · Hardware

## Telefono

L'app nasce per iPhone, perché lo stack verificato (Core ML per Whisper, Metal per llama.cpp) è quello. Android resta possibile in seguito: whisper.cpp e llama.cpp girano anche lì. Le misure reali andranno fatte anche su iPhone non recenti, per capire il dispositivo minimo (H-01).

Le stime di consumo della prima ricerca (VAD, trascrizione e modello linguistico in continuo, tra il 15% e il 25% di batteria all'ora) **non sono misure** e vanno verificate. Sono comunque il motivo per cui l'ascolto non è continuo ([`docs/02-architettura.md`](../docs/02-architettura.md#attivazione)).

## Custodie con batteria (valutazione di marzo 2026)

Per il pubblico del progetto conta il peso. Sono state escluse le custodie che aggiungono più di circa 130 g, perché poco adatte a mani con tremore, e quelle con pulsanti laterali rigidi. Il comportamento termico sotto carico va verificato sul campo. Nessun modello è stato acquistato né provato.

## ✗ Il "Guscio" (scartato)

La roadmap hardware di marzo 2026 proponeva un dispositivo dedicato in tre varianti, basato su un computer su scheda con NPU, per esempio Rockchip RK3588S o Qualcomm QCS6490, che avrebbe eseguito tutta la pipeline al posto del telefono.

È stato scartato ([ADR-0007](../docs/decisioni/ADR-0007-indossabile-satellite.md)):

- un oggetto che esegue modelli da 1–2 GB richiede batteria, dissipazione e costi incompatibili con un indossabile piccolo ed economico;
- duplicherebbe il lavoro di porting già necessario per l'iPhone;
- i costi e i margini stimati allora non avevano basi verificate.

## ✓ Il satellite indossabile

Un oggetto semplice collegato al telefono via Bluetooth Low Energy:

- **microfono MEMS** vicino alla bocca, per migliorare il segnale in ambienti rumorosi;
- **IMU** (accelerometro e giroscopio), per gesti di attivazione e, in futuro, per lo studio del movimento;
- **motore di vibrazione**, per indizi tattili discreti;
- **guscio** progettato per mani con tremore o destrezza ridotta.

Non esegue modelli. I file saranno pubblicati con licenza CERN-OHL-S.

Da definire con la co-progettazione: dove si porta (clip, bracciale, collana), come si ricarica, quale gesto attiva l'ascolto.
