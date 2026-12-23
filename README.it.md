<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="block-storage-tco: Nella fase 1, la sola archiviazione a blocchi differisce più della differenza totale. Test di sensibilità: con dischi più lenti, l'ordine si inverte." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**Due cloud pubblici, una migrazione, 36 mesi: nella fase 1, la sola archiviazione a blocchi differisce già di USD 110.506,60, più dell'intera differenza tra i due fornitori.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21955051-0f766e)](https://doi.org/10.5281/zenodo.21955051)
![codice: Apache-2.0](https://img.shields.io/badge/codice-Apache--2.0-0f766e)
![documentazione e risultati derivati: CC BY 4.0](https://img.shields.io/badge/docs%20%26%20outputs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![test: 99](https://img.shields.io/badge/test-99-0f766e)
![prezzi catturati il 2026-08-13](https://img.shields.io/badge/prezzi%20catturati-2026--08--13-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18549/badge)](https://www.bestpractices.dev/projects/18549)

</div>

> [!IMPORTANT]
> **Risultato.** Per una migrazione di dodici server valutata a San Paolo il **13 agosto 2026**, AWS costa meno di IBM
> Cloud in entrambe le fasi. Nella fase 1 la differenza è di **USD 97.832,16 in 36 mesi**, con un obiettivo di prestazioni del disco più alto (10 IOPS per GB) su quattro dei dodici server. Il piano sigillato si contraddice su due dei quattro: la sua
> mappatura dei server assegna loro l'obiettivo più alto, ma la sua matrice di parità no. Un emendamento fatto dopo la
> cattura dei prezzi ha registrato il conflitto e ha mantenuto l'obiettivo più alto, uguale sui due cloud. Con dischi
> generici su quei due, la differenza scende a **USD 10.164,35**. In un test di sensibilità con un obiettivo di 3 IOPS
> per GB su tutti e dodici, IBM Cloud costa **USD 25.669,61** in meno (vedere i limiti noti del modello).

> [!WARNING]
> **Il prezzo è una fotografia, non un listino.** Tutti i prezzi qui riportati sono stati serviti il **2026-08-13** e non
> sono quelli di oggi. Il carico dei dodici server è sintetico (ipotesi dichiarata, non telemetria). Leggete il risultato
> come «con questi prezzi e queste ipotesi» e ricatturate prima di riutilizzare qualsiasi numero.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="110.507 USD, differenza dell'archiviazione a blocchi in 36 mesi (fase 1); 97.832 USD, differenza totale tra i fornitori (fase 1); 10.164 USD, differenza della fase 1 con dischi generici su due server di database; −25.670 USD, test di sensibilità: fase 1 con dischi generici su tutti i server; IBM costa meno" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Questo repository è l'**evidenza e il calcolo** alla base di uno studio di caso sulla migrazione di un parco locale verso il
cloud pubblico: i record di prezzo catturati dagli endpoint pubblici dei fornitori, la versione pubblica del codice che li ha catturati, i modelli
deterministici di costo e di code costruiti su di essi, test dei risultati principali e dei limiti calcolati e un ponte crittografico
verso la catena di provenienza sigillata dello studio. Il **testo dell'articolo non è qui, di proposito**; ambito e motivo in
[`docs/adr/ADR-001-scope-and-divergences.md`](docs/adr/ADR-001-scope-and-divergences.md).

## Cosa apporta

1. **Prezzi che si verificano, non che si citano.** 46 record JSON di prezzo (43 dalle API pubbliche dei fornitori, 3
   tabelle estratte da pagine pubbliche) e 4 pagine HTML salvate, tutti catturati il 2026-08-13 con il percorso della
   richiesta registrato. I record di AWS conservano i prodotti interrogati, con accanto l'SHA-256 del file completo del
   fornitore. 96 delle 110 righe di [`output/tabelas/dimensionamento.csv`](output/tabelas/dimensionamento.csv) indicano un file di origine; le altre 14 (archiviazione a oggetti, traffico in uscita, rete, piano di controllo del cluster) dicono `ver trilha`; i loro prezzi unitari, tranne quello del piano di controllo IBM, che il modello considera gratuito, sono in [`output/tabelas/precos-unitarios.csv`](output/tabelas/precos-unitarios.csv).
2. **Un piano di costo registrato prima della cattura dei prezzi, con le sue modifiche agli atti.** La griglia di dimensionamento,
   il vettore di domanda, la matrice di parità commerciale e la condizione di rottura sono stati sigillati prima del primo file
   di prezzo ([`PREREGISTRATION.md`](PREREGISTRATION.md), che cita già due prezzi visti durante la stesura; il registro conserva l'ordine, autoattestato, senza marca temporale esterna). Sono seguiti otto emendamenti datati, ciascuno un file in `configs/`; il più grande ha spostato la differenza della fase 2 dal 96,5%
   al 23,0%.
3. **Una pipeline che ricostruisce i numeri.** `python3 run_all.py` rigenera le 16 tabelle CSV dai record di prezzo
   congelati, esegue 99 test e verifica il sigillo di integrità.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/gap-it-dark.svg">
  <img alt="Scomposizione per voce della differenza di 36 mesi tra IBM Cloud e AWS nelle due fasi: l'archiviazione a blocchi pesa 110.507 USD nella fase 1 contro una differenza totale di 97.832 USD, e 216.751 USD nella fase 2 contro 128.447 USD" src="assets/brand/gap-it-light.svg" width="100%">
</picture>

## Guardatelo in funzione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Registrazione del terminale: python3 make_provenance.py --verify ricalcola il sigillo dell'albero e le due fasi della catena sigillata; python3 run_all.py rigenera le tabelle e i test passano" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## In sintesi

| | |
|---|---|
| Data di cattura | 2026-08-13 (un solo giorno, entrambi i fornitori) |
| Regioni | IBM Cloud `br-sao` · AWS `sa-east-1` |
| Valuta e paese di fatturazione | USD e `USA` su entrambi i lati (bloccati prima della cattura) |
| Orizzonte | 36 mesi, 730 ore al mese |
| Evidenza | 46 record JSON di prezzo + 4 pagine HTML, hash sigillati |
| Modello | solo libreria standard; `matplotlib` soltanto per ridisegnare le figure |
| Test | 99 (tre richiedono `matplotlib` e vengono saltati se manca) |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/block-storage-tco.git
cd block-storage-tco
python3 run_all.py                 # solo libreria standard
```

Coda attesa dell'output:

```text
=== tests ===
Ran 99 tests in 2.9s

OK (skipped=3)

=== integrity (fresh checksums + bridge to the sealed chain) ===
[OK] 179 files verified
[OK] tree_hash <recomputed over this tree; the value is recorded in provenance.json>
[OK] sealed stage 'environment' recomputes to e116b39d689216d7ee6b936adc6133dd8532071fa07ce16c39fa2c379b1e543d
[OK] sealed stage 'data' recomputes to d1221100a76ce4e0bdd90dedd20e029d063a3b46d7a31f9bb706b63173d5ca95

[OK] every result regenerated, every test green, integrity verified
```

Le due righe `sealed stage` sono hash di fase della **catena di provenienza sigillata** dello studio, ricalcolati qui a
partire dai file pubblicati. Vedere [`PROVENANCE.md`](PROVENANCE.md).

## Risultati

**Il parco.** Dodici server: sei server di database (da `banco-1` a `banco-6`) e sei di applicazione (da `app-1` ad `app-6`), da 2 a 8 vCPU, da 4 a 32 GB di RAM e da 100 a 2.048 GB di disco; tre di essi (`banco-1`, `app-2`, `app-6`) hanno un requisito di servizio a cui si applica il moltiplicatore di dimensionamento, e solo `app-2` ha un obiettivo di latenza. La **fase 1** li porta così come sono su server virtuali (lift-and-shift); la **fase 2** modernizza il disegno: database gestiti, Kubernetes e serverless dove il progetto lo indica.

Costo totale di proprietà a 36 mesi, dimensionato sulla specifica dei dodici server
([`output/tabelas/tco-resumo.csv`](output/tabelas/tco-resumo.csv)):

| Fase | IBM Cloud (USD) | AWS (USD) | Differenza (USD) | IBM costa di più | Più economica |
|---|---:|---:|---:|---:|---|
| 1: lift-and-shift | 384.802,19 | 286.970,04 | 97.832,16 | 34,1% | AWS |
| 2: modernizzazione | 686.676,61 | 558.229,74 | 128.446,87 | 23,0% | AWS |

Da dove viene la differenza, fase 1 ([`output/tabelas/tco-por-item.csv`](output/tabelas/tco-por-item.csv)):

| Voce di costo | IBM Cloud (USD) | AWS (USD) | Differenza (USD) |
|---|---:|---:|---:|
| **Archiviazione a blocchi** | 181.525,31 | 71.018,72 | **+110.506,60** |
| Calcolo | 115.526,88 | 118.874,95 | −3.348,07 |
| Archiviazione a oggetti | 38.432,38 | 52.483,60 | −14.051,22 |
| Traffico in uscita | 39.912,54 | 33.177,60 | +6.734,94 |
| Backup | 5.761,07 | 7.867,37 | −2.106,30 |
| Bilanciatori | 3.644,01 | 3.547,80 | +96,21 |

Fase 2, in cui i due cloud pagano lo stesso numero di repliche di calcolo; le quote sommano 100% prima dell'arrotondamento e lo superano
nell'archiviazione a blocchi perché il sovrapprezzo dei servizi gestiti va nel verso opposto
([`output/tabelas/decomposicao-do-gap.csv`](output/tabelas/decomposicao-do-gap.csv)):

| Voce di costo | IBM Cloud (USD) | AWS (USD) | Differenza (USD) | Quota della differenza |
|---|---:|---:|---:|---:|
| **Archiviazione a blocchi** | 340.314,80 | 123.563,31 | **+216.751,50** | 168,7% |
| Extra dei servizi gestiti | 70.926,82 | 160.712,71 | −89.785,89 | −69,9% |
| Calcolo | 192.486,68 | 186.065,91 | +6.420,77 | 5,0% |
| Archiviazione a oggetti | 38.432,38 | 52.483,60 | −14.051,22 | −10,9% |
| Traffico in uscita | 39.912,54 | 33.177,60 | +6.734,94 | 5,2% |
| Backup | 2.186,56 | 0,00 | +2.186,56 | 1,7% |
| Bilanciatori | 1.500,98 | 1.182,60 | +318,38 | 0,2% |
| Livello IA | 915,84 | 1.044,00 | −128,16 | −0,1% |

![TCO a 36 mesi scomposto per voce di costo](output/figuras/figura-4-tco-empilhado.png)

Sono stati confrontati due metodi di dimensionamento: **iso-specifica** (eguagliare vCPU e RAM di ogni server esistente) e
**iso-SLA** (aggiungere margine finché il 95° percentile stimato del tempo di risposta rispetta il requisito di 200 ms). Il
modello a code ricava il punto di funzionamento invece di supporlo: con il coefficiente di variazione di base del tempo di servizio (1,2), ×1,50 è il più piccolo moltiplicatore della griglia
pre-registrata il cui p95 stimato (166,26 ms) rispetta l'obiettivo
([`output/tabelas/filas-ponto-iso-sla.csv`](output/tabelas/filas-ponto-iso-sla.csv)). Il percentile deriva da
un'approssimazione di traffico intenso applicata a un'utilizzazione di 0,5, fuori dal regime per cui è stata ricavata:
leggetelo come illustrazione di dove si trova il punto di funzionamento, non come latenza misurata.

## Cosa si afferma e cosa no

| Affermato | Non affermato |
|---|---|
| I record congelati riportano una cattura il 2026-08-13 da endpoint pubblici e contengono gli indirizzi delle richieste; i test verificano i checksum dei file pubblicati | Che qualcuno di essi sia il prezzo di oggi, o che gli hash provino ciò che i fornitori hanno servito |
| L'aritmetica su di essi è deterministica e rieseguibile: 16 tabelle su 16 vengono rigenerate byte per byte | Che il carico sia reale: tasso di arrivo, tempo di servizio e variazione sono ipotesi dichiarate su un'azienda fittizia |
| AWS costa meno in entrambe le fasi in ogni punto della scansione pre-registrata | Che la differenza percentuale sia stabile: si muove con il metodo di dimensionamento, da 26,2% a 34,1% (fase 1) |
| Con le prestazioni dei dischi ipotizzate, l'archiviazione a blocchi è maggiore dell'intera differenza in entrambe le fasi, e togliere quella riga inverte la classifica | Che valga per qualsiasi disco: un test di sensibilità con dischi generici su tutti i server inverte la fase 1 (vedere i limiti noti del modello) |
| Il registro, autoattestato, riporta il piano prima del primo file di prezzo; le modifiche successive pubblicate qui sono emendamenti datati | Che il verdetto «non possa essere regolato»: otto emendamenti sono stati fatti dopo l'inizio della cattura, ciascuno un file datato in `configs/` |
| La condizione di rottura pre-registrata è stata valutata su 24 confronti (fase × moltiplicatore × fornitore), meno della griglia registrata; 8 superano il 10% di differenza tra i metodi di dimensionamento, tutti a ×2,5 e ×3,0 | Che il dimensionamento non conti mai: tra ×1,25 e ×2,00, incluso il punto di funzionamento, la differenza resta tra 4,8% e 9,4% |
| I due cloud valutati in dollari americani a prezzo di listino, paese di fatturazione USA | Imposte e tasse brasiliane (ISS, PIS/COFINS, IOF), il listino in reais di IBM, sconti negoziati, o ciò che mostrerebbe una fattura a São Paulo |

**Congelato.** Le risposte `/pricing` di IBM Cloud non sono versionate per data, quindi una cattura fatta oggi
restituirebbe altri numeri e non potrebbe essere confrontata byte per byte. I record del 2026-08-13 sono evidenza
congelata: i loro hash sono sigillati e `run_all.py` non li sovrascrive mai. Il codice di cattura è pubblicato perché il
percorso possa essere verificato e rieseguito contro il catalogo di oggi, in un'altra cartella.

## Limiti noti del modello

Il modello è meno rigoroso di quanto suggeriscano le prime tabelle nei punti seguenti. I numeri pubblicati sopra non cambiano, perché la release `v1.7.1` e il suo DOI devono continuare a significare
ciò che significavano; la tabella dice quanto ciascun punto potrebbe spostare la **differenza**, uno alla volta, rispetto
alla base pubblicata (97.832,16 nella fase 1, 128.446,87 nella fase 2). `tests/test_known_limits.py` ricalcola ogni effetto che ha un numero. Arrotondamento: le differenze derivano da valori non arrotondati; sottrarre i totali arrotondati stampa 97.832,15 nella fase 1, come fanno il test e l'articolo.

| Limite | Effetto sulla differenza se corretto | AWS resta più economica |
|---|---|---|
| **Parità di IOPS.** `banco-1` e `banco-5` sono dimensionati sul livello di IOPS provisionati, abbinamento deciso nell'emendamento 03, dopo la cattura dei prezzi; la matrice sigillata nomina solo `banco-4` e `app-4`. Con entrambi su dischi generici, la riga dei blocchi si riduce molto. La tabella di sensibilità copre solo `banco-1` | fase 1: −87.667,81 (a 10.164,35); fase 2: −65.344,01 (a 63.102,86) | sì, in entrambe le fasi |
| **Test di sensibilità: dischi generici su tutti i server.** Lo studio ipotizza 10 IOPS per GB per `banco-1`, `banco-4`, `banco-5` e `app-4` (per `banco-4` e `app-4`, con l'emendamento 03, perché il progetto non specificava l'obiettivo di IOPS); questa riga fissa a 3 IOPS per GB l'obiettivo di prestazioni dei dischi dei dodici server nella fase 1, per i 36 mesi, ai prezzi del 2026-08-13. `banco-4` e `app-4` richiedono elevato throughput di scrittura o di I/O; per `banco-4` il progetto dichiara che senza IOPS provisionati quel requisito non è soddisfatto | fase 1: IBM Cloud costa 25.669,61 in meno; fase 2: differenza di 56.721,61 | no nella fase 1, sì nella fase 2 |
| **Archiviazione di DocumentDB fatturata tre volte.** Il modello moltiplica l'archiviazione consumata per il numero di repliche; la tariffa AWS è per GB consumato di un volume di cluster condiviso | fase 2: +18.396,03 | sì |
| **Istanza di riferimento di RDS.** Il motivo registrato per valutare il cluster con un'istanza di riferimento di un'altra famiglia non regge nel file catturato, che riporta il prodotto multi-AZ con istanza di standby leggibile in quattro taglie | fase 2: −13.718,16 | sì |
| **Repliche fatturate.** La parità vale per il calcolo; per il disco no (MongoDB 2 contro 3, Redis 2 contro 0). Il README afferma parità solo per il calcolo | fase 2: +9.198,01 (MongoDB a 2) o −5.940,70 (disco di Redis rimosso) | sì |
| **Quota gratuita gp3 e crescita mensile.** Una sola quota gratuita è applicata a tutte le repliche insieme invece di una per volume (da sola: +1.347,37), e il costo del mese 0, quota inclusa, è moltiplicato per la crescita del disco (sola crescita: −1.330,47). I due errori quasi si annullano | fase 1: −304,47; fase 2: −15,10 (solo la crescita) | sì |
| **Backup e scaglione S3.** Il backup resta alla dimensione iniziale mentre il disco cresce; S3 supera lo scaglione di 51.200 GB al mese 32 | fase 1: −659,74 (backup), +23,75 (S3) | sì |
| **Spareggio degli SKU.** Il codice sceglie lo SKU più economico e poi il più piccolo; la pre-registrazione dice prima il più piccolo. Cambia solo ElastiCache | fase 2: −1.208,88 | sì |
| **Unità degli host gestiti.** Il prezzo mensile dell'host IBM è ricavato da metriche orarie e per GB-mese; solo MongoDB torna a 730 ore. Per gli altri motori la correzione, segno compreso, dipende dalla convenzione sulle ore | fase 2: non calcolato | non dimostrato |
| **Servizi AWS omessi.** Il progetto elenca un NAT Gateway (fase 1) e un API Gateway (fase 2) su AWS; il modello non valuta nessuno dei due e nessuna tariffa è stata catturata. Solo l'omissione del NAT Gateway è dichiarata (emendamento 03) | non calcolato; entrambe le omissioni favoriscono AWS | non dimostrato |
| **I/O di DocumentDB non fatturato.** Il file AWS catturato elenca USD 0,28 per milione di richieste di I/O; il modello fattura solo istanze e archiviazione, e gli input non dichiarano un volume di I/O | fase 2: minore se fatturato (ogni 100 IOPS sostenute valgono circa 2.649,02 in 36 mesi; circa 4.800 chiuderebbero la differenza) | dipende dal volume |
| **Database gestiti su host interi.** Il Redis e il PostgreSQL gestiti di IBM sono valutati sulla taglia di host successiva (`banco-6` su 4-16 per un fabbisogno di 2-8; `banco-3` su 8-32 per 6-24), mentre gli stessi file elencano tariffe per vCPU e per GB | fase 2: −16.842,72 se l'allocazione per risorsa è ammessa | sì |
| **Unità e base del traffico.** Un terabyte è preso come 1.024 GB benché i gradini di IBM siano decimali (nessuno viene attraversato); il bilanciatore di IBM nella fase 2 fattura i dati elaborati su tutta l'uscita delle applicazioni, inclusi 0,71 TB che girano su serverless | due fasi: +161,41 (1.000 GB per TB); fase 2: −304,92 (base del bilanciatore) | sì |
| **Scenario di impegno non eseguito.** La pre-registrazione nomina un impegno di un anno su entrambi i lati; nessuna tariffa di impegno di IBM è stata catturata e i termini riservati di AWS nei file di offerta non sono letti | non calcolato | non dimostrato |
| **Punto di latenza.** Il p95 a ×1,50 è un'approssimazione di traffico intenso a un'utilizzazione di 0,5; la domanda per istanza non è dichiarata negli ingressi | non è un costo | n/a |
| **Condizione di rottura.** La griglia pre-registrata è 7 utilizzazioni × 4 valori di variazione × 7 moltiplicatori; il valutatore itera 24 confronti di fase, moltiplicatore e fornitore | non è un costo | n/a |

Cosa significa per chi legge: AWS resta più economica con ciascuna correzione calcolata da sola; il test di sensibilità con un obiettivo di 3 IOPS per GB inverte la fase 1. Le correzioni della fase 1 applicate insieme (parità di IOPS, franchigia e crescita di gp3, backup e S3) lasciano una differenza di 8.519,26, prima del NAT Gateway che il progetto prevede e il modello non valuta. La **dimensione** della differenza e, nella fase 1, la sua direzione dipendono dalle prestazioni dei dischi ipotizzate. Sono emersi anche problemi negli strumenti di cattura: il controllo di evidenza minima del
manifesto può stampare un esito positivo con evidenza mancante, e gli script di cattura non isolano un nuovo snapshot da
quello congelato. Non toccano le tabelle pubblicate.

## Integrità

Due sigilli indipendenti, descritti per intero in [`PROVENANCE.md`](PROVENANCE.md):

```bash
python3 make_provenance.py --verify      # questo albero corrisponde ai propri checksum
shasum -a 256 -c checksums.sha256        # oppure l'elenco dei digest in testo semplice
```

- **Sigillo dell'albero** (`tree_hash`): radice di Merkle RFC 6962 su `179` file: tutti quelli versionati, tranne `assets/demo/`, `checksums.sha256` e `provenance.json`. Le
  registrazioni del terminale in `assets/demo/` stampano questo sigillo, perciò restano fuori da esso.
- **Ponte verso la catena sigillata**: due fasi della catena di hash dello studio, l'ambiente congelato e i 46 record JSON
  di prezzo, vengono ricalcolate qui dai file pubblicati e confrontate con i valori sigillati (ultima esecuzione
  `20260816-premio-isolado-v31`, ROOT `30970fff…`). Le quattro pagine HTML e gli altri file sigillati sono coperti solo dal
  sigillo dell'albero; le fasi che custodiscono file non pubblicati non possono essere ricalcolate qui.
- **Storico dei sigilli.** Il sigillo dell'albero della versione `v1.7.1`, a cui punta il DOI, è registrato in
  [`docs/seal-history.json`](docs/seal-history.json), con il motivo per cui il sigillo attuale è diverso.

## Struttura

```text
run_all.py             punto di ingresso unico: ricostruire -> testare -> verificare
make_provenance.py     checksum nuovi + ponte verso la catena sigillata
src/                   cattura (IBM, AWS), catalogo, modello di costo, modello a code, figure
configs/               caso, ipotesi di carico, progetto tecnico, emendamenti, fasi della catena
data/precos/api/       43 record JSON di prezzo (percorso API pubblico)
data/precos/manual/    3 tabelle di prezzo estratte da pagine pubbliche
data/evidencia/        4 pagine HTML salvate, con hash, come evidenza di ciò che è stato servito
output/tabelas/        16 file CSV, tutti rigenerati dal codice pubblicato
output/figuras/        5 figure, ridisegnate da src/figuras.py (i byte dipendono dai font; un file ridisegnato può non superare il sigillo)
assets/                banner del README, schede dei risultati, grafico e registrazione della dimostrazione (generati da codice)
docs/                  decisioni (adr/) e il registro della catena
tests/                 99 test: risultati principali, limiti noti, leggi, determinismo, integrità, numeri del README
```

## Contribuire, sicurezza, licenza

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (segnalate le
vulnerabilità in privato) · codice sotto [Apache-2.0](LICENSES/Apache-2.0.txt), documentazione e risultati derivati sotto
[CC BY 4.0](LICENSES/CC-BY-4.0.txt); vedere il [`NOTICE`](NOTICE) per i termini dei fornitori che si applicano ai record di
prezzo catturati.

## Autore

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sito](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Pagina di questo repository](https://ulissesflores.com/it/repositorios/block-storage-tco)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

```bibtex
@software{flores_block_storage_tco,
  author    = {Flores, Carlos Ulisses},
  title     = {Block storage decides the bill: audited public-cloud price capture
               and a deterministic 36-month TCO model},
  year      = {2026},
  version   = {1.7.1},
  doi       = {10.5281/zenodo.21955051},
  publisher = {Zenodo},
  url       = {https://doi.org/10.5281/zenodo.21955051}
}
```

Il DOI qui sopra è il **DOI del concetto**: risolve sempre alla versione più recente. Per fissare esattamente il contenuto
che avete letto, citate il DOI di versione di quella release, riportato nel record di Zenodo. Metadati leggibili da
macchina: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

> **Perché il tag e `main` differiscono.** Zenodo conia il DOI di versione *a partire* dalla release di GitHub, quindi
> l'albero del tag non può contenere il proprio DOI di versione. Ogni release è seguita da un commit di riempimento che
> registra l'identificativo appena coniato in `CITATION.cff`; questo cambia il digest dei metadati e nient'altro nei
> risultati o nell'evidenza.

## Riferimenti

- IBM Cloud Global Catalog API: <https://globalcatalog.cloud.ibm.com/api/v1>
- AWS Price List Bulk API: <https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json>
- Kingman, J. F. C. (1961). The single server queue in heavy traffic. *Mathematical Proceedings of the Cambridge
  Philosophical Society*, 57(4), 902–904. <https://doi.org/10.1017/S0305004100036094>
- Kingman, J. F. C. (1962). On queues in heavy traffic. *Journal of the Royal Statistical Society: Series B*, 24(2),
  383–392. <https://doi.org/10.1111/j.2517-6161.1962.tb00465.x>
- Laurie, B., Langley, A., & Kasper, E. (2013). *Certificate Transparency* (RFC 6962).
  <https://doi.org/10.17487/RFC6962>
- Haber, S., & Stornetta, W. S. (1991). How to time-stamp a digital document. *Journal of Cryptology*, 3(2), 99–111.
  <https://doi.org/10.1007/BF00196791>
