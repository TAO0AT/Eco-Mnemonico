# ADR-0007 · L'indossabile è un satellite

**Stato:** accettata. Sostituisce l'ipotesi del "Guscio" (marzo 2026).

## Contesto

La prima roadmap hardware prevedeva un "Guscio": un computer su scheda con NPU (per esempio Rockchip RK3588S) che avrebbe eseguito tutta la pipeline al posto dello smartphone. A una revisione risulta poco realistico: modelli da 1–2 GB, batteria, calore e costi non stanno in un oggetto piccolo ed economico.

## Decisione

L'indossabile è un **satellite** del telefono: microfono MEMS vicino alla bocca, sensore di movimento (IMU), motore di vibrazione, Bluetooth Low Energy. Non esegue modelli. Tutta l'inferenza resta sul telefono.

## Conseguenze

- L'hardware resta semplice, economico e riproducibile da un fab lab.
- Il guscio può essere progettato per l'ergonomia (tremore, destrezza ridotta) invece che per la dissipazione del calore.
- I file saranno pubblicati con licenza CERN-OHL-S.
- La ricerca sui computer su scheda resta documentata in [`research/06-hardware.md`](../../research/06-hardware.md) come alternativa scartata.
