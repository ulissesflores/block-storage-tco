<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="block-storage-tco: Na fase 1, só o armazenamento em bloco difere mais que a diferença total. Teste de sensibilidade: com discos mais lentos, a ordem se inverte." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**Duas nuvens públicas, uma migração, 36 meses: na fase 1, só o armazenamento em bloco já difere em USD 110.506,60, mais que toda a diferença entre os dois provedores.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21955051-0f766e)](https://doi.org/10.5281/zenodo.21955051)
![código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-0f766e)
![documentação e saídas derivadas: CC BY 4.0](https://img.shields.io/badge/docs%20%26%20outputs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![testes: 99](https://img.shields.io/badge/testes-99-0f766e)
![preços capturados em 2026-08-13](https://img.shields.io/badge/pre%C3%A7os%20capturados-2026--08--13-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18549/badge)](https://www.bestpractices.dev/projects/18549)

</div>

> [!IMPORTANT]
> **Achado.** Para uma migração de doze servidores precificada em São Paulo em **13 de agosto de 2026**, a AWS é mais
> barata que a IBM Cloud nas duas fases. Na fase 1 a diferença é de **USD 97.832,16 em 36 meses**, com um alvo de disco
> mais alto (10 IOPS por GB) em quatro dos doze servidores. O plano selado se contradiz sobre dois dos quatro: o
> mapeamento dos servidores lhes dá o alvo mais alto, mas a matriz de paridade não. Uma emenda feita depois da captura
> dos preços registrou o conflito e manteve o alvo mais alto, igual nas duas nuvens. Com discos de uso geral nesses
> dois, a diferença cai para **USD 10.164,35**. Num teste de sensibilidade com alvo de 3 IOPS por GB nos doze, a IBM
> Cloud fica **USD 25.669,61** mais barata (veja os limites conhecidos do modelo).

> [!WARNING]
> **Preço é uma foto, não uma tabela de preços.** Todos os preços aqui foram servidos em **2026-08-13** e não são os de hoje.
> A carga dos doze servidores é sintética (premissa declarada, não telemetria). Leia o resultado como "com estes preços e
> estas premissas" e recapture antes de reutilizar qualquer número.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="110.507 USD, diferença do armazenamento em bloco em 36 meses (fase 1); 97.832 USD, diferença total entre os provedores (fase 1); 10.164 USD, diferença da fase 1 com discos de uso geral em dois servidores de banco de dados; −25.670 USD, sensibilidade: fase 1 com discos de uso geral em todos os servidores; IBM é mais barata" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

Este repositório é a **evidência e o cálculo** por trás de um estudo de caso sobre a migração de uma infraestrutura local para a
nuvem pública: os registros de preço capturados dos endpoints públicos dos provedores, a versão pública do código que os capturou, os
modelos determinísticos de custo e de filas construídos sobre eles, testes dos resultados principais e dos limites calculados e uma
ponte criptográfica até a cadeia de proveniência selada do estudo. O **texto do artigo não está aqui, de propósito**;
escopo e motivo em [`docs/adr/ADR-001-scope-and-divergences.md`](docs/adr/ADR-001-scope-and-divergences.md).

## O que isto contribui

1. **Preços que se auditam, não que se citam.** 46 registros JSON de preço (43 das APIs públicas dos provedores, 3 tabelas
   extraídas de páginas públicas) e 4 páginas HTML salvas, todos capturados em 2026-08-13 com o caminho da requisição
   registrado. Os registros da AWS guardam os produtos consultados, com o SHA-256 do arquivo completo do provedor ao lado.
   96 das 110 linhas de [`output/tabelas/dimensionamento.csv`](output/tabelas/dimensionamento.csv) listam um arquivo de origem; as outras 14 (armazenamento de objetos, saída de dados, rede, plano de controle do cluster) dizem `ver trilha`; os preços unitários delas, menos o do plano de controle da IBM, que o modelo trata como gratuito, estão em [`output/tabelas/precos-unitarios.csv`](output/tabelas/precos-unitarios.csv).
2. **Um plano de custo registrado antes da captura dos preços, com as mudanças dele no registro.** A grade de dimensionamento,
   o vetor de demanda, a matriz de paridade comercial e a condição de ruptura foram selados antes do primeiro arquivo de
   preço ([`PREREGISTRATION.md`](PREREGISTRATION.md), que já cita dois preços vistos durante a redação; o registro encadeado guarda a ordem, atestado por nós mesmos, sem carimbo de tempo externo). Oito emendas datadas vieram depois, cada uma um arquivo em `configs/`; a maior moveu a diferença da fase 2 de 96,5% para 23,0%.
3. **Um pipeline que reconstrói os números.** `python3 run_all.py` regenera as 16 tabelas CSV a partir dos registros de
   preço congelados, roda 99 testes e verifica o selo de integridade.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/gap-pt-BR-dark.svg">
  <img alt="Decomposição por item da diferença de 36 meses entre IBM Cloud e AWS nas duas fases: o armazenamento em bloco soma 110.507 USD na fase 1 contra uma diferença total de 97.832 USD, e 216.751 USD na fase 2 contra 128.447 USD" src="assets/brand/gap-pt-BR-light.svg" width="100%">
</picture>

## Veja funcionando

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Gravação de terminal: python3 make_provenance.py --verify recalcula o selo da árvore e os dois estágios da cadeia selada; python3 run_all.py regenera as tabelas e os testes passam" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## Em resumo

| | |
|---|---|
| Data da captura | 2026-08-13 (um único dia, os dois provedores) |
| Regiões | IBM Cloud `br-sao` · AWS `sa-east-1` |
| Moeda e país de cobrança | USD e `USA` nos dois lados (travados antes da captura) |
| Horizonte | 36 meses, 730 horas por mês |
| Evidência | 46 registros JSON de preço + 4 páginas HTML, hashes selados |
| Modelo | só biblioteca padrão; `matplotlib` apenas para redesenhar as figuras |
| Testes | 99 (três precisam de `matplotlib` e são pulados sem ele) |

## Início rápido

```bash
git clone https://github.com/ulissesflores/block-storage-tco.git
cd block-storage-tco
python3 run_all.py                 # só biblioteca padrão
```

Final esperado da saída:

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

As duas linhas `sealed stage` são hashes de estágio da **cadeia de proveniência selada** do estudo, recalculados aqui a
partir dos arquivos publicados. Veja [`PROVENANCE.md`](PROVENANCE.md).

## Resultados

**O parque.** Doze servidores: seis servidores de banco de dados (`banco-1` a `banco-6`) e seis de aplicação (`app-1` a `app-6`), de 2 a 8 vCPU, de 4 a 32 GB de RAM e de 100 a 2.048 GB de disco; três deles (`banco-1`, `app-2`, `app-6`) têm um requisito de serviço ao qual o multiplicador de dimensionamento se aplica, e só o `app-2` tem meta de latência. A **fase 1** leva os servidores como estão para servidores virtuais (lift-and-shift); a **fase 2** moderniza o desenho: bancos gerenciados, Kubernetes e serverless onde o projeto indica.

Custo total de propriedade em 36 meses, dimensionado pela especificação dos doze servidores
([`output/tabelas/tco-resumo.csv`](output/tabelas/tco-resumo.csv)):

| Fase | IBM Cloud (USD) | AWS (USD) | Diferença (USD) | IBM custa mais | Mais barata |
|---|---:|---:|---:|---:|---|
| 1: lift-and-shift | 384.802,19 | 286.970,04 | 97.832,16 | 34,1% | AWS |
| 2: modernização | 686.676,61 | 558.229,74 | 128.446,87 | 23,0% | AWS |

De onde vem a diferença, fase 1 ([`output/tabelas/tco-por-item.csv`](output/tabelas/tco-por-item.csv)):

| Item de custo | IBM Cloud (USD) | AWS (USD) | Diferença (USD) |
|---|---:|---:|---:|
| **Armazenamento em bloco** | 181.525,31 | 71.018,72 | **+110.506,60** |
| Computação | 115.526,88 | 118.874,95 | −3.348,07 |
| Armazenamento de objetos | 38.432,38 | 52.483,60 | −14.051,22 |
| Saída de dados | 39.912,54 | 33.177,60 | +6.734,94 |
| Backup | 5.761,07 | 7.867,37 | −2.106,30 |
| Balanceadores | 3.644,01 | 3.547,80 | +96,21 |

Fase 2, em que as duas nuvens pagam o mesmo número de réplicas de computação; as partes somam 100% antes do arredondamento e passam disso no
armazenamento em bloco porque o custo adicional dos serviços gerenciados vai no sentido oposto
([`output/tabelas/decomposicao-do-gap.csv`](output/tabelas/decomposicao-do-gap.csv)):

| Item de custo | IBM Cloud (USD) | AWS (USD) | Diferença (USD) | Parte da diferença |
|---|---:|---:|---:|---:|
| **Armazenamento em bloco** | 340.314,80 | 123.563,31 | **+216.751,50** | 168,7% |
| Adicional dos gerenciados | 70.926,82 | 160.712,71 | −89.785,89 | −69,9% |
| Computação | 192.486,68 | 186.065,91 | +6.420,77 | 5,0% |
| Armazenamento de objetos | 38.432,38 | 52.483,60 | −14.051,22 | −10,9% |
| Saída de dados | 39.912,54 | 33.177,60 | +6.734,94 | 5,2% |
| Backup | 2.186,56 | 0,00 | +2.186,56 | 1,7% |
| Balanceadores | 1.500,98 | 1.182,60 | +318,38 | 0,2% |
| Camada de IA | 915,84 | 1.044,00 | −128,16 | −0,1% |

![TCO de 36 meses decomposto por item de custo](output/figuras/figura-4-tco-empilhado.png)

Dois métodos de dimensionamento foram comparados: **iso-especificação** (igualar vCPU e RAM de cada servidor existente) e
**iso-SLA** (somar folga até o percentil 95 estimado do tempo de resposta caber no requisito de 200 ms). O modelo de
filas deriva o ponto de operação em vez de supô-lo: com o coeficiente de variação de base do tempo de serviço (1,2), ×1,50 é o menor multiplicador da grade pré-registrada cujo p95
estimado (166,26 ms) cabe na meta
([`output/tabelas/filas-ponto-iso-sla.csv`](output/tabelas/filas-ponto-iso-sla.csv)). O percentil vem de uma aproximação de
tráfego pesado aplicada a uma utilização de 0,5, fora do regime para o qual foi derivada: leia-o como ilustração de onde
fica o ponto de operação, não como latência medida.

## O que é e o que não é afirmado

| Afirmado | Não afirmado |
|---|---|
| Os registros congelados relatam uma captura em 2026-08-13 em endpoints públicos e trazem os endereços das requisições; os testes conferem os checksums dos arquivos publicados | Que algum deles seja o preço de hoje, ou que os hashes provem o que os provedores serviram |
| A aritmética sobre eles é determinística e reexecutável: 16 de 16 tabelas são regeneradas byte a byte | Que a carga seja real: taxa de chegada, tempo de serviço e variação são premissas declaradas sobre uma empresa fictícia |
| A AWS é mais barata nas duas fases em todos os pontos da varredura pré-registrada | Que a diferença percentual seja estável: ela se move com o método de dimensionamento, de 26,2% a 34,1% (fase 1) |
| Com o desempenho de disco suposto, o armazenamento em bloco é maior que a diferença inteira nas duas fases, e tirar essa linha inverte o ranking | Que valha para qualquer disco: um teste de sensibilidade com discos de uso geral em todos os servidores inverte a fase 1 (veja os limites conhecidos do modelo) |
| O registro encadeado, atestado por nós, traz o plano antes do primeiro arquivo de preço; as mudanças posteriores publicadas aqui são emendas datadas | Que o veredito "não possa ser ajustado": oito emendas foram feitas depois de a captura começar, cada uma um arquivo datado em `configs/` |
| A condição de ruptura pré-registrada foi avaliada em 24 comparações (fase × multiplicador × provedor), menos que a grade registrada; 8 passam de 10% de diferença entre métodos de dimensionamento, todas em ×2,5 e ×3,0 | Que o dimensionamento nunca importe: entre ×1,25 e ×2,00, incluindo o ponto de operação, a diferença fica entre 4,8% e 9,4% |
| As duas nuvens precificadas em dólares americanos a preço de tabela, país de cobrança EUA | Tributos e taxas brasileiros (ISS, PIS/COFINS, IOF), a tabela de preços em reais da IBM, descontos negociados, ou o que uma fatura em São Paulo mostraria |

**Congelado.** As respostas `/pricing` da IBM Cloud não são versionadas por data, então uma captura feita hoje devolveria
outros números e não poderia ser comparada byte a byte. Os registros de 2026-08-13 são evidência congelada: seus hashes
estão selados e o `run_all.py` nunca os sobrescreve. O código de captura é publicado para que o caminho possa ser
auditado e reexecutado contra o catálogo de hoje, em outro diretório.

## Limites conhecidos do modelo

O modelo é menos rigoroso do que as primeiras tabelas sugerem nos pontos abaixo. Os números publicados acima não mudam, porque o release `v1.7.1` e o seu DOI precisam continuar significando o
que significavam; a tabela diz quanto cada ponto poderia mover a **diferença**, um de cada vez, contra a linha de base
publicada (97.832,16 na fase 1, 128.446,87 na fase 2). `tests/test_known_limits.py` recalcula todo efeito que tem número. Arredondamento: as diferenças vêm de valores não arredondados; subtrair os totais arredondados imprime 97.832,15 na fase 1, como fazem o teste e o artigo.

| Limite | Efeito na diferença se corrigido | AWS segue mais barata |
|---|---|---|
| **Paridade de IOPS.** `banco-1` e `banco-5` são dimensionados na faixa de IOPS provisionadas, par decidido na emenda 03, depois da captura dos preços; a matriz selada nomeia só `banco-4` e `app-4` para ela. Com os dois em disco de uso geral, a linha de bloco encolhe muito. A tabela de sensibilidade cobre só o `banco-1` | fase 1: −87.667,81 (para 10.164,35); fase 2: −65.344,01 (para 63.102,86) | sim, nas duas fases |
| **Teste de sensibilidade: discos de uso geral em todos os servidores.** O estudo supõe 10 IOPS por GB para `banco-1`, `banco-4`, `banco-5` e `app-4` (para `banco-4` e `app-4`, pela emenda 03, porque o projeto não especificava o alvo de IOPS); esta linha fixa em 3 IOPS por GB o alvo de disco da fase 1 dos doze, nos 36 meses, aos preços de 2026-08-13. `banco-4` e `app-4` têm exigência de alta vazão de escrita ou de E/S; para o `banco-4`, o projeto declara que sem IOPS provisionadas ela não é atendida | fase 1: IBM Cloud mais barata em 25.669,61; fase 2: diferença de 56.721,61 | não na fase 1, sim na fase 2 |
| **Armazenamento do DocumentDB cobrado três vezes.** O modelo multiplica o armazenamento consumido pelo número de réplicas; a tarifa da AWS é por GB consumido de um volume de cluster compartilhado | fase 2: +18.396,03 | sim |
| **Instância de referência do RDS.** O motivo registrado para precificar o cluster com uma instância de referência de outra família não se sustenta no arquivo capturado, que lista o produto multi-AZ com instância em espera acessível para leitura em quatro tamanhos | fase 2: −13.718,16 | sim |
| **Réplicas cobradas.** A paridade vale na computação; no disco não (MongoDB 2 contra 3, Redis 2 contra 0). O README afirma paridade só na computação | fase 2: +9.198,01 (MongoDB em 2) ou −5.940,70 (disco do Redis removido) | sim |
| **Cota gratuita do gp3 e crescimento mensal.** Uma só cota gratuita é aplicada a todas as réplicas juntas, em vez de uma por volume (sozinha: +1.347,37), e o custo do mês 0, já com a cota, é multiplicado pelo crescimento do disco (sozinho: −1.330,47). Os dois erros quase se anulam | fase 1: −304,47; fase 2: −15,10 (só o crescimento) | sim |
| **Backup e faixa do S3.** O backup fica no tamanho inicial enquanto o disco cresce; o S3 cruza a faixa de 51.200 GB no mês 32 | fase 1: −659,74 (backup), +23,75 (S3) | sim |
| **Desempate de SKU.** O código escolhe o SKU mais barato e depois o menor; o pré-registro diz menor primeiro. Só o ElastiCache muda | fase 2: −1.208,88 | sim |
| **Unidade dos hosts gerenciados.** O preço mensal do host da IBM é inferido de métricas por hora e por GB-mês; só o MongoDB fecha em 730 horas. Nos outros motores a correção, inclusive o sinal, depende da convenção de horas | fase 2: não calculado | não demonstrado |
| **Serviços da AWS omitidos.** O desenho lista um NAT Gateway (fase 1) e um API Gateway (fase 2) na AWS; o modelo não precifica nenhum dos dois e nenhuma tarifa deles foi capturada. Só a omissão do NAT Gateway está declarada (emenda 03) | não calculado; as duas omissões favorecem a AWS | não demonstrado |
| **E/S do DocumentDB não cobrada.** O arquivo capturado da AWS lista US$ 0,28 por milhão de requisições de E/S; o modelo cobra só instâncias e armazenamento, e as entradas não declaram volume de E/S | fase 2: menor se cobrada (cada 100 IOPS sustentadas valem cerca de 2.649,02 em 36 meses; cerca de 4.800 fechariam a diferença) | depende do volume |
| **Bancos gerenciados em hosts inteiros.** O Redis e o PostgreSQL gerenciados da IBM são precificados no próximo tamanho de host acima (`banco-6` em 4-16 para uma necessidade de 2-8; `banco-3` em 8-32 para 6-24), enquanto os mesmos arquivos listam tarifas por vCPU e por GB | fase 2: −16.842,72 se a alocação por recurso for permitida | sim |
| **Unidades e base de tráfego.** Um terabyte é tomado como 1.024 GB, embora os degraus da IBM sejam decimais (nenhum degrau é cruzado); o balanceador da IBM na fase 2 cobra dados processados sobre toda a saída das aplicações, inclusive 0,71 TB que roda em serverless | duas fases: +161,41 (1.000 GB por TB); fase 2: −304,92 (base do balanceador) | sim |
| **Cenário de compromisso não rodado.** O pré-registro nomeia um compromisso de um ano dos dois lados; nenhuma tarifa de compromisso da IBM foi capturada e os termos reservados da AWS nos arquivos de oferta não são lidos | não calculado | não demonstrado |
| **Ponto de latência.** O p95 em ×1,50 é uma aproximação de tráfego pesado a uma utilização de 0,5; a demanda por instância não está declarada nas entradas | não é custo | n/a |
| **Condição de ruptura.** A grade pré-registrada é 7 utilizações × 4 valores de variação × 7 multiplicadores; o avaliador itera 24 comparações de fase, multiplicador e provedor | não é custo | n/a |

O que isso significa para quem lê: a AWS segue mais barata em cada correção calculada isoladamente; o teste de sensibilidade com alvo de 3 IOPS por GB inverte a fase 1. As correções da fase 1 aplicadas juntas (paridade de IOPS, cota e crescimento do gp3, backup e S3) deixam uma diferença de 8.519,26, antes do NAT Gateway que o desenho prevê e o modelo não precifica. O **tamanho** da diferença e, na fase 1, a direção dela dependem do desempenho de disco suposto. Também foram encontrados problemas na ferramenta de captura: a verificação de evidência mínima do manifesto pode indicar
aprovação mesmo com evidência faltando, e os scripts de captura não isolam um snapshot novo do congelado. Eles não tocam as
tabelas publicadas.

## Integridade

Dois selos independentes, descritos por inteiro em [`PROVENANCE.md`](PROVENANCE.md):

```bash
python3 make_provenance.py --verify      # esta árvore bate com seus próprios checksums
shasum -a 256 -c checksums.sha256        # ou a lista de digests em texto simples
```

- **Selo da árvore** (`tree_hash`): raiz de Merkle RFC 6962 sobre `179` arquivos: todos os versionados, menos `assets/demo/`, `checksums.sha256` e `provenance.json`. As
  gravações de terminal em `assets/demo/` imprimem esse selo, por isso ficam fora dele.
- **Ponte para a cadeia selada**: dois estágios da cadeia de hashes do estudo, o ambiente congelado e os 46 registros
  JSON de preço, são recalculados aqui a partir dos arquivos publicados e comparados com os valores selados (última
  execução `20260816-premio-isolado-v31`, ROOT `30970fff…`). As quatro páginas HTML e os outros arquivos selados são cobertos apenas pelo selo da árvore; os estágios que guardam arquivos não publicados não podem ser recalculados aqui.
- **Histórico de selos.** O selo da árvore da versão `v1.7.1`, para a qual o DOI aponta, está registrado em
  [`docs/seal-history.json`](docs/seal-history.json), com o motivo de o selo atual ser diferente.

## Estrutura

```text
run_all.py             ponto de entrada único: reconstruir -> testar -> verificar
make_provenance.py     checksums novos + ponte para a cadeia selada
src/                   captura (IBM, AWS), catálogo, modelo de custo, modelo de filas, figuras
configs/               caso, premissas de carga, projeto técnico, emendas, estágios da cadeia
data/precos/api/       43 registros JSON de preço (caminho de API público)
data/precos/manual/    3 tabelas de preço extraídas de páginas públicas
data/evidencia/        4 páginas HTML salvas, com hash, como evidência do que foi servido
output/tabelas/        16 arquivos CSV, todos regenerados pelo código publicado
output/figuras/        5 figuras, redesenhadas por src/figuras.py (os bytes dependem das fontes; um redesenho pode reprovar no selo)
assets/                banner do README, cartões de achados, gráfico e gravação da demonstração (gerados por código)
docs/                  decisões (adr/) e o livro-razão da cadeia
tests/                 99 testes: resultados principais, limites conhecidos, leis, determinismo, integridade, números do README
```

## Contribuir, segurança, licença

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (relate
vulnerabilidades em privado) · código sob [Apache-2.0](LICENSES/Apache-2.0.txt), documentação e saídas derivadas sob
[CC BY 4.0](LICENSES/CC-BY-4.0.txt); veja o [`NOTICE`](NOTICE) para os termos dos provedores que se aplicam aos registros
de preço capturados.

## Autor

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Site](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/block-storage-tco)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Como citar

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

O DOI acima é o **DOI do conceito**: ele sempre resolve para a versão mais recente. Para fixar exatamente o conteúdo que
você leu, cite o DOI da versão daquele release, que consta no registro do Zenodo. Metadados legíveis por máquina:
[`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

> **Por que a tag e a `main` diferem.** O Zenodo cunha o DOI de versão *a partir* do release do GitHub, então a árvore da
> tag não pode conter o próprio DOI de versão. Cada release é seguido por um commit de preenchimento que registra o
> identificador recém-cunhado no `CITATION.cff`; isso muda o digest dos metadados e nada mais nos resultados ou na evidência.

## Referências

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
