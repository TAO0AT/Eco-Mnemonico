# ADR-0002 · Benessere, non diagnosi

**Stato:** accettata

## Contesto

Il parlato contiene segnali utili per lo screening del declino cognitivo, e la ricerca sui biomarcatori vocali è attiva (per esempio la [PROCESS Challenge, ICASSP 2025](https://arxiv.org/abs/2412.15230)). Sarebbe tentante aggiungerli all'app.

Nel diritto UE la qualificazione come dispositivo medico dipende dalla destinazione d'uso dichiarata (MDCG 2019-11, rev. 1 giugno 2025). Una funzione diagnostica o di monitoraggio porterebbe il software sotto il regolamento (UE) 2017/745, con un percorso di certificazione di anni.

## Decisione

Eco Mnemonico è un ausilio alla conversazione, destinato al benessere. Non diagnostica, non monitora il decorso, non produce punteggi né report clinici. I biomarcatori vocali restano fuori dal prodotto.

## Conseguenze

- Si può arrivare agli utenti in tempi compatibili con un progetto di ricerca.
- Ogni nuova funzione va valutata contro questo confine prima di scriverla.
- Se un giorno servisse un uso clinico, sarà un prodotto separato con il suo percorso regolatorio.
- Resta da verificare con un esperto come si qualifica un software di benessere rivolto a persone con una diagnosi (H-10).
