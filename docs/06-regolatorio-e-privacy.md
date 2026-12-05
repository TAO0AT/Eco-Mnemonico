# 06 · Regolatorio e privacy

*Questa pagina riassume le scelte di progetto. Non è una consulenza legale. Prima di qualsiasi rilascio servirà una revisione di un esperto di MDR e di protezione dei dati.*

## Benessere o dispositivo medico

Nel diritto UE, la qualificazione di un software come dispositivo medico dipende dalla sua **destinazione d'uso dichiarata**, non dalla tecnologia. La guida di riferimento è la MDCG 2019-11 ([testo](https://health.ec.europa.eu/document/download/b45335c5-1679-4c71-a91c-fc7a4d37f12b_en)), rivista nel giugno 2025. La revisione ha chiarito la destinazione d'uso e la regola 11, la regola di classificazione del software ([sintesi di Emergo](https://www.emergobyul.com/news/european-revision-primary-software-guidance-mdcg-2019-11-revision-1-small-changes-meaningful)). Il considerando 19 del regolamento (UE) 2017/745 esclude espressamente il software destinato a scopi di stile di vita e benessere.

**Scelta di progetto** ([ADR-0002](decisioni/ADR-0002-benessere-non-diagnosi.md)): Eco Mnemonico è un ausilio alla conversazione destinato al benessere. Quindi:

- non diagnostica, non monitora e non predice una malattia o il suo decorso;
- non produce punteggi, report clinici o allarmi;
- non si presenta come terapia o riabilitazione;
- i biomarcatori vocali restano fuori dal prodotto.

Ogni funzione nuova va valutata contro questo confine prima di essere scritta. Se in futuro si volesse un uso clinico, sarà un percorso di certificazione separato e dichiarato.

**Da verificare con un esperto (H-10):** un software pensato per persone con una diagnosi (Parkinson, MCI) resta fuori dall'MDR se la destinazione d'uso è il solo supporto alla conversazione? La revisione del 2025 rende questa domanda più delicata, non meno.

## Protezione dei dati

### Nell'uso quotidiano

- **Nessun audio salvato.** L'audio passa dal microfono al VAD e alla trascrizione, poi viene scartato.
- **Testo solo in memoria volatile**, per pochi minuti, cancellato alla fine della sessione.
- **Nessuna trasmissione.** L'app non ha bisogno di rete per funzionare e non invia telemetria.
- **Il vocabolario personale** resta sul telefono, inserito e modificabile dalla persona e dalla famiglia.

Il trattamento resta comunque **sul dispositivo dell'utente** e riguarda anche la voce di chi gli sta intorno. Le indicazioni d'uso devono chiedere di avvisare gli interlocutori. L'attivazione deve essere esplicita e visibile. La qualificazione giuridica dell'ascolto in presenza di terzi va verificata con un legale (H-11).

### Nella ricerca

Le registrazioni raccolte per calibrare e adattare i modelli sono **dati relativi alla salute**, categoria particolare ai sensi dell'art. 9 GDPR. Per questo:

- si raccolgono solo con consenso informato esplicito, dopo una DPIA e con un protocollo approvato da un comitato etico;
- restano su una macchina dedicata e cifrata, usata solo per il progetto;
- ogni registrazione porta con sé le proprie condizioni d'uso, in un formato aperto;
- il **ritiro del consenso** cancella i dati e fa rifare il fine-tuning senza di essi ([ADR-0006](decisioni/ADR-0006-consenso-revocabile.md)).

**In questo repository non ci sono e non ci saranno dati di persone reali** ([`07-dati.md`](07-dati.md)).

## Licenze di terze parti

Un componente che non è disponibile con licenza compatibile con un rilascio aperto (MIT, Apache-2.0 o equivalenti) o che richiede il cloud viene scartato. Lo stato delle licenze dei componenti studiati è in [`research/03-stack-on-device.md`](../research/03-stack-on-device.md).
