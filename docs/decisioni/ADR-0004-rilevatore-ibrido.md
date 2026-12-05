# ADR-0004 · Rilevatore di blocco ibrido

**Stato:** accettata. Le soglie sono da calibrare.

## Contesto

Una pausa non è un blocco. Si fanno pause per respirare, per enfasi, alla fine di una frase. Un rilevatore basato solo sul silenzio interverrebbe di continuo. Uno basato solo sulle parole si fiderebbe troppo della trascrizione.

Il rilevatore è passato per tre versioni ([storia](../../research/02-rilevamento-del-blocco.md)):

- **v0**: guardava solo l'ultima parola;
- **v2**: buffer delle ultime 8 parole e tre regole lessicali;
- **v3**: unisce la probabilità di voce di Silero alle regole lessicali.

## Decisione

Si adotta la v3, con tre fasce di silenzio (< 0,8 s; 0,8–1,5 s; > 1,5 s) e due segnali: incompletezza lessicale e probabilità di voce del VAD. La regola "nessun verbo nelle ultime parole" della v2 viene **tolta**: con una lista di verbi necessariamente incompleta produceva falsi positivi su frasi complete. Viene sostituita da una regola sulle parole funzionali finali (articoli, preposizioni, congiunzioni, riempitivi) e da un elenco di espressioni di ricerca («come si chiama», «non mi viene»).

L'implementazione di riferimento è [`reference/eco_mnemonico/detector.py`](../../reference/eco_mnemonico/detector.py).

## Conseguenze

- Il rilevatore funziona anche senza VAD neurale (modalità solo lessicale), utile come ripiego.
- Le soglie 0,8 / 1,5 s e 0,25 / 0,45 / 0,75 sono ragionate ma **non calibrate**. La calibrazione su parlato reale è un lavoro di ricerca a sé (H-02).
- Gli elenchi di parole sono per l'italiano. Altre lingue richiedono elenchi propri.
