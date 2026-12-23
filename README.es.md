<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="block-storage-tco: En la fase 1, solo el almacenamiento en bloques difiere más que la diferencia total. Prueba de sensibilidad: con discos más lentos, el orden se invierte." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**Dos nubes públicas, una migración, 36 meses: en la fase 1, solo el almacenamiento en bloques ya difiere en USD 110.506,60, más que toda la diferencia entre los dos proveedores.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21955051-0f766e)](https://doi.org/10.5281/zenodo.21955051)
![código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-0f766e)
![documentación y salidas derivadas: CC BY 4.0](https://img.shields.io/badge/docs%20%26%20outputs-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![pruebas: 99](https://img.shields.io/badge/pruebas-99-0f766e)
![precios capturados el 2026-08-13](https://img.shields.io/badge/precios%20capturados-2026--08--13-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18549/badge)](https://www.bestpractices.dev/projects/18549)

</div>

> [!IMPORTANT]
> **Hallazgo.** Para una migración de doce servidores valorada en São Paulo el **13 de agosto de 2026**, AWS es más
> barata que IBM Cloud en las dos fases. En la fase 1 la diferencia es de **USD 97.832,16 en 36 meses**, con un objetivo
> de disco más alto (10 IOPS por GB) en cuatro de los doce servidores. El plan sellado se contradice sobre dos de los
> cuatro: su asignación de servidores les da el objetivo más alto, pero su matriz de paridad no. Una enmienda hecha
> después de capturar los precios registró el conflicto y mantuvo el objetivo más alto, igual en las dos nubes. Con
> discos de uso general en esos dos, la diferencia baja a **USD 10.164,35**. En una prueba de sensibilidad con un
> objetivo de 3 IOPS por GB en los doce, IBM Cloud es **USD 25.669,61** más barata (véanse los límites conocidos del
> modelo).

> [!WARNING]
> **El precio es una foto, no una lista de precios.** Todos los precios de aquí se sirvieron el **2026-08-13** y no son los
> de hoy. La carga de los doce servidores es sintética (supuesto declarado, no telemetría). Lea el resultado como «con estos
> precios y estos supuestos» y vuelva a capturar antes de reutilizar cualquier número.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="110.507 USD, diferencia del almacenamiento en bloques en 36 meses (fase 1); 97.832 USD, diferencia total entre los proveedores (fase 1); 10.164 USD, diferencia de la fase 1 con discos de uso general en dos servidores de base de datos; −25.670 USD, sensibilidad: fase 1 con discos de uso general en todos los servidores; IBM, más barata" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Este repositorio es la **evidencia y el cálculo** detrás de un estudio de caso sobre la migración de una infraestructura local a la
nube pública: los registros de precio capturados de los endpoints públicos de los proveedores, la versión pública del código que los capturó,
los modelos deterministas de coste y de colas construidos sobre ellos, pruebas de los resultados principales y de los límites calculados y un
puente criptográfico hasta la cadena de procedencia sellada del estudio. El **texto del artículo no está aquí, a
propósito**; alcance y motivo en [`docs/adr/ADR-001-scope-and-divergences.md`](docs/adr/ADR-001-scope-and-divergences.md).

## Qué aporta

1. **Precios que se auditan, no que se citan.** 46 registros JSON de precio (43 de las API públicas de los proveedores, 3
   tablas extraídas de páginas públicas) y 4 páginas HTML guardadas, todos capturados el 2026-08-13 con la ruta de la
   petición registrada. Los registros de AWS conservan los productos consultados, con el SHA-256 del archivo completo del
   proveedor al lado. 96 de las 110 líneas de [`output/tabelas/dimensionamento.csv`](output/tabelas/dimensionamento.csv) indican un archivo de origen; las otras 14 (almacenamiento de objetos, salida de datos, red, plano de control del clúster) dicen `ver trilha`; sus precios unitarios, salvo el del plano de control de IBM, que el modelo toma como gratuito, están en [`output/tabelas/precos-unitarios.csv`](output/tabelas/precos-unitarios.csv).
2. **Un plan de coste registrado antes de la captura de precios, con sus cambios en el registro.** La rejilla de dimensionamiento,
   el vector de demanda, la matriz de paridad comercial y la condición de ruptura se sellaron antes del primer archivo de
   precios ([`PREREGISTRATION.md`](PREREGISTRATION.md), que ya cita dos precios vistos durante la redacción; el libro mayor guarda el orden, autoatestado, sin sello de tiempo externo). Siguieron ocho enmiendas fechadas, cada una un archivo en `configs/`; la mayor movió la diferencia de la fase 2 del 96,5% al 23,0%.
3. **Un pipeline que reconstruye los números.** `python3 run_all.py` regenera las 16 tablas CSV a partir de los registros
   de precio congelados, ejecuta 99 pruebas y verifica el sello de integridad.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/gap-es-dark.svg">
  <img alt="Descomposición por partida de la diferencia de 36 meses entre IBM Cloud y AWS en las dos fases: el almacenamiento en bloques suma 110.507 USD en la fase 1 frente a una diferencia total de 97.832 USD, y 216.751 USD en la fase 2 frente a 128.447 USD" src="assets/brand/gap-es-light.svg" width="100%">
</picture>

## Véalo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Grabación de terminal: python3 make_provenance.py --verify recalcula el sello del árbol y las dos etapas de la cadena sellada; python3 run_all.py regenera las tablas y las pruebas pasan" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## De un vistazo

| | |
|---|---|
| Fecha de captura | 2026-08-13 (un solo día, los dos proveedores) |
| Regiones | IBM Cloud `br-sao` · AWS `sa-east-1` |
| Moneda y país de facturación | USD y `USA` en ambos lados (fijados antes de la captura) |
| Horizonte | 36 meses, 730 horas por mes |
| Evidencia | 46 registros JSON de precio + 4 páginas HTML, hashes sellados |
| Modelo | solo biblioteca estándar; `matplotlib` únicamente para redibujar las figuras |
| Pruebas | 99 (tres necesitan `matplotlib` y se omiten sin él) |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/block-storage-tco.git
cd block-storage-tco
python3 run_all.py                 # solo biblioteca estándar
```

Final esperado de la salida:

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

Las dos líneas `sealed stage` son hashes de etapa de la **cadena de procedencia sellada** del estudio, recalculados aquí a
partir de los archivos publicados. Véase [`PROVENANCE.md`](PROVENANCE.md).

## Resultados

**El parque.** Doce servidores: seis servidores de base de datos (`banco-1` a `banco-6`) y seis de aplicación (`app-1` a `app-6`), de 2 a 8 vCPU, de 4 a 32 GB de RAM y de 100 a 2.048 GB de disco; tres de ellos (`banco-1`, `app-2`, `app-6`) tienen un requisito de servicio al que se aplica el multiplicador de dimensionamiento, y solo `app-2` tiene un objetivo de latencia. La **fase 1** los lleva tal como están a servidores virtuales (lift-and-shift); la **fase 2** moderniza el diseño: bases de datos gestionadas, Kubernetes y serverless donde el proyecto lo indica.

Coste total de propiedad a 36 meses, dimensionado según la especificación de los doce servidores
([`output/tabelas/tco-resumo.csv`](output/tabelas/tco-resumo.csv)):

| Fase | IBM Cloud (USD) | AWS (USD) | Diferencia (USD) | IBM cuesta más | Más barata |
|---|---:|---:|---:|---:|---|
| 1: lift-and-shift | 384.802,19 | 286.970,04 | 97.832,16 | 34,1% | AWS |
| 2: modernización | 686.676,61 | 558.229,74 | 128.446,87 | 23,0% | AWS |

De dónde viene la diferencia, fase 1 ([`output/tabelas/tco-por-item.csv`](output/tabelas/tco-por-item.csv)):

| Partida de coste | IBM Cloud (USD) | AWS (USD) | Diferencia (USD) |
|---|---:|---:|---:|
| **Almacenamiento en bloques** | 181.525,31 | 71.018,72 | **+110.506,60** |
| Cómputo | 115.526,88 | 118.874,95 | −3.348,07 |
| Almacenamiento de objetos | 38.432,38 | 52.483,60 | −14.051,22 |
| Salida de datos | 39.912,54 | 33.177,60 | +6.734,94 |
| Copia de seguridad | 5.761,07 | 7.867,37 | −2.106,30 |
| Balanceadores | 3.644,01 | 3.547,80 | +96,21 |

Fase 2, en la que las dos nubes pagan el mismo número de réplicas de cómputo; las partes suman 100% antes del redondeo y lo superan en el
almacenamiento en bloques porque el sobrecoste de los servicios gestionados va en sentido contrario
([`output/tabelas/decomposicao-do-gap.csv`](output/tabelas/decomposicao-do-gap.csv)):

| Partida de coste | IBM Cloud (USD) | AWS (USD) | Diferencia (USD) | Parte de la diferencia |
|---|---:|---:|---:|---:|
| **Almacenamiento en bloques** | 340.314,80 | 123.563,31 | **+216.751,50** | 168,7% |
| Adicional de gestionados | 70.926,82 | 160.712,71 | −89.785,89 | −69,9% |
| Cómputo | 192.486,68 | 186.065,91 | +6.420,77 | 5,0% |
| Almacenamiento de objetos | 38.432,38 | 52.483,60 | −14.051,22 | −10,9% |
| Salida de datos | 39.912,54 | 33.177,60 | +6.734,94 | 5,2% |
| Copia de seguridad | 2.186,56 | 0,00 | +2.186,56 | 1,7% |
| Balanceadores | 1.500,98 | 1.182,60 | +318,38 | 0,2% |
| Capa de IA | 915,84 | 1.044,00 | −128,16 | −0,1% |

![TCO a 36 meses descompuesto por partida de coste](output/figuras/figura-4-tco-empilhado.png)

Se compararon dos métodos de dimensionamiento: **iso-especificación** (igualar vCPU y RAM de cada servidor existente) e
**iso-SLA** (añadir holgura hasta que el percentil 95 estimado del tiempo de respuesta cumpla el requisito de 200 ms). El
modelo de colas deriva el punto de operación en lugar de suponerlo: con el coeficiente de variación de base del tiempo de servicio (1,2), ×1,50 es el menor multiplicador de la rejilla
prerregistrada cuyo p95 estimado (166,26 ms) cumple el objetivo
([`output/tabelas/filas-ponto-iso-sla.csv`](output/tabelas/filas-ponto-iso-sla.csv)). El percentil sale de una
aproximación de tráfico intenso aplicada a una utilización de 0,5, fuera del régimen para el que se derivó: léalo como
ilustración de dónde está el punto de operación, no como latencia medida.

## Qué se afirma y qué no

| Afirmado | No afirmado |
|---|---|
| Los registros congelados declaran una captura el 2026-08-13 en endpoints públicos y llevan las direcciones de las solicitudes; las pruebas comprueban las sumas de verificación de los archivos publicados | Que alguno de ellos sea el precio de hoy, o que los hashes prueben lo que sirvieron los proveedores |
| La aritmética sobre ellos es determinista y reejecutable: 16 de 16 tablas se regeneran byte a byte | Que la carga sea real: tasa de llegada, tiempo de servicio y variación son supuestos declarados sobre una empresa ficticia |
| AWS es más barata en las dos fases en todos los puntos del barrido prerregistrado | Que la diferencia porcentual sea estable: se mueve con el método de dimensionamiento, de 26,2% a 34,1% (fase 1) |
| Con el rendimiento de disco supuesto, el almacenamiento en bloques es mayor que la diferencia entera en las dos fases, y quitar esa línea invierte el ranking | Que valga para cualquier disco: una prueba de sensibilidad con discos de uso general en todos los servidores invierte la fase 1 (véanse los límites conocidos del modelo) |
| El libro mayor, autoatestado, recoge el plan antes del primer archivo de precios; los cambios posteriores publicados aquí son enmiendas fechadas | Que el veredicto «no pueda ajustarse»: se hicieron ocho enmiendas después de empezar la captura, cada una un archivo fechado en `configs/` |
| La condición de ruptura prerregistrada se evaluó en 24 comparaciones (fase × multiplicador × proveedor), menos que la rejilla registrada; 8 superan el 10% de diferencia entre métodos de dimensionamiento, todos en ×2,5 y ×3,0 | Que el dimensionamiento nunca importe: entre ×1,25 y ×2,00, incluido el punto de operación, la diferencia queda entre 4,8% y 9,4% |
| Las dos nubes valoradas en dólares estadounidenses a precio de lista, país de facturación EE. UU. | Impuestos y tasas brasileños (ISS, PIS/COFINS, IOF), la lista de precios en reales de IBM, descuentos negociados, o lo que mostraría una factura en São Paulo |

**Congelado.** Las respuestas `/pricing` de IBM Cloud no están versionadas por fecha, así que una captura hecha hoy
devolvería otros números y no podría compararse byte a byte. Los registros del 2026-08-13 son evidencia congelada: sus
hashes están sellados y `run_all.py` nunca los sobrescribe. El código de captura se publica para que la ruta pueda
auditarse y reejecutarse contra el catálogo de hoy, en otro directorio.

## Límites conocidos del modelo

El modelo es menos riguroso de lo que sugieren las primeras tablas en los puntos siguientes. Los números publicados arriba no cambian, porque el release `v1.7.1` y su DOI deben seguir significando lo que
significaban; la tabla indica cuánto podría mover cada punto la **diferencia**, de uno en uno, frente a la línea base
publicada (97.832,16 en la fase 1, 128.446,87 en la fase 2). `tests/test_known_limits.py` recalcula cada efecto que tiene número. Redondeo: las diferencias salen de valores sin redondear; restar los totales redondeados imprime 97.832,15 en la fase 1, como hacen la prueba y el artículo.

| Límite | Efecto en la diferencia si se corrige | AWS sigue siendo más barata |
|---|---|---|
| **Paridad de IOPS.** `banco-1` y `banco-5` se dimensionan en el nivel de IOPS aprovisionadas, emparejamiento decidido en la enmienda 03, después de capturar los precios; la matriz sellada nombra solo `banco-4` y `app-4` para él. Con ambos en disco de uso general, la línea de bloques se reduce mucho. La tabla de sensibilidad cubre solo `banco-1` | fase 1: −87.667,81 (hasta 10.164,35); fase 2: −65.344,01 (hasta 63.102,86) | sí, en las dos fases |
| **Prueba de sensibilidad: discos de uso general en todos los servidores.** El estudio supone 10 IOPS por GB para `banco-1`, `banco-4`, `banco-5` y `app-4` (para `banco-4` y `app-4`, por la enmienda 03, porque el diseño no especificaba el objetivo de IOPS); esta fila fija en 3 IOPS por GB el objetivo de disco de la fase 1 de los doce, durante los 36 meses, a los precios de 2026-08-13. `banco-4` y `app-4` exigen alto rendimiento de escritura o de E/S; para `banco-4`, el diseño declara que sin IOPS aprovisionadas esa exigencia no se cumple | fase 1: IBM Cloud más barata en 25.669,61; fase 2: diferencia de 56.721,61 | no en la fase 1, sí en la fase 2 |
| **Almacenamiento de DocumentDB cobrado tres veces.** El modelo multiplica el almacenamiento consumido por el número de réplicas; la tarifa de AWS es por GB consumido de un volumen de clúster compartido | fase 2: +18.396,03 | sí |
| **Instancia de referencia de RDS.** El motivo registrado para valorar el clúster con una instancia de referencia de otra familia no se sostiene en el archivo capturado, que recoge el producto multi-AZ con instancia en espera que admite lecturas en cuatro tamaños | fase 2: −13.718,16 | sí |
| **Réplicas facturadas.** La paridad vale en cómputo; en disco no (MongoDB 2 frente a 3, Redis 2 frente a 0). El README afirma paridad solo en cómputo | fase 2: +9.198,01 (MongoDB en 2) o −5.940,70 (disco de Redis retirado) | sí |
| **Cuota gratuita de gp3 y crecimiento mensual.** Una sola cuota gratuita se aplica a todas las réplicas juntas en vez de una por volumen (sola: +1.347,37), y el coste del mes 0, con la cuota incluida, se multiplica por el crecimiento del disco (solo crecimiento: −1.330,47). Los dos errores casi se anulan | fase 1: −304,47; fase 2: −15,10 (solo el crecimiento) | sí |
| **Backup y tramo de S3.** El backup se queda en su tamaño inicial mientras el disco crece; S3 cruza el tramo de 51.200 GB en el mes 32 | fase 1: −659,74 (backup), +23,75 (S3) | sí |
| **Desempate de SKU.** El código elige el SKU más barato y luego el menor; el prerregistro dice menor primero. Solo cambia ElastiCache | fase 2: −1.208,88 | sí |
| **Unidad de los hosts gestionados.** El precio mensual del host de IBM se infiere de métricas por hora y por GB-mes; solo MongoDB cuadra en 730 horas. En los demás motores la corrección, incluido su signo, depende de la convención de horas | fase 2: no calculado | no demostrado |
| **Servicios de AWS omitidos.** El diseño lista un NAT Gateway (fase 1) y un API Gateway (fase 2) en AWS; el modelo no valora ninguno de los dos y no se capturó ninguna tarifa de ellos. Solo la omisión del NAT Gateway está declarada (enmienda 03) | no calculado; las dos omisiones favorecen a AWS | no demostrado |
| **E/S de DocumentDB no facturada.** El archivo capturado de AWS lista USD 0,28 por millón de solicitudes de E/S; el modelo factura solo instancias y almacenamiento, y las entradas no declaran volumen de E/S | fase 2: menor si se factura (cada 100 IOPS sostenidas son unos 2.649,02 en 36 meses; unas 4.800 cerrarían la diferencia) | depende del volumen |
| **Bases de datos gestionadas en hosts enteros.** El Redis y el PostgreSQL gestionados de IBM se valoran en el siguiente tamaño de host por encima (`banco-6` en 4-16 para una necesidad de 2-8; `banco-3` en 8-32 para 6-24), mientras que los mismos archivos listan tarifas por vCPU y por GB | fase 2: −16.842,72 si se permite la asignación por recurso | sí |
| **Unidades y base de tráfico.** Un terabyte se toma como 1.024 GB aunque los escalones de IBM son decimales (no se cruza ninguno); el balanceador de IBM en la fase 2 factura datos procesados sobre toda la salida de las aplicaciones, incluidos 0,71 TB que corren en serverless | dos fases: +161,41 (1.000 GB por TB); fase 2: −304,92 (base del balanceador) | sí |
| **Escenario de compromiso no ejecutado.** El prerregistro nombra un compromiso de un año en ambos lados; no se capturó ninguna tarifa de compromiso de IBM y los términos reservados de AWS en los archivos de oferta no se leen | no calculado | no demostrado |
| **Punto de latencia.** El p95 en ×1,50 es una aproximación de tráfico intenso con una utilización de 0,5; la demanda por instancia no está declarada en las entradas | no es coste | n/a |
| **Condición de ruptura.** La rejilla prerregistrada es 7 utilizaciones × 4 valores de variación × 7 multiplicadores; el evaluador itera 24 comparaciones de fase, multiplicador y proveedor | no es coste | n/a |

Qué significa esto para quien lee: AWS sigue siendo más barata con cada corrección calculada por separado; la prueba de sensibilidad con un objetivo de 3 IOPS por GB invierte la fase 1. Las correcciones de la fase 1 aplicadas juntas (paridad de IOPS, cuota y crecimiento de gp3, backup y S3) dejan una diferencia de 8.519,26, antes del NAT Gateway que prevé el diseño y que el modelo no valora. El **tamaño** de la diferencia y, en la fase 1, su dirección dependen del rendimiento de disco supuesto. También se detectaron problemas en la herramienta de captura: la comprobación de
evidencia mínima del manifiesto puede dar el visto bueno aunque falte evidencia, y los scripts de captura no aíslan un
snapshot nuevo del congelado. No tocan las tablas publicadas.

## Integridad

Dos sellos independientes, descritos por completo en [`PROVENANCE.md`](PROVENANCE.md):

```bash
python3 make_provenance.py --verify      # este árbol coincide con sus propios checksums
shasum -a 256 -c checksums.sha256        # o la lista de digests en texto plano
```

- **Sello del árbol** (`tree_hash`): raíz de Merkle RFC 6962 sobre `179` archivos: todos los versionados, salvo `assets/demo/`, `checksums.sha256` y `provenance.json`. Las
  grabaciones de terminal de `assets/demo/` imprimen ese sello, por eso quedan fuera de él.
- **Puente a la cadena sellada**: dos etapas de la cadena de hashes del estudio, el entorno congelado y los 46 registros
  JSON de precio, se recalculan aquí a partir de los archivos publicados y se comparan con los valores sellados (última
  ejecución `20260816-premio-isolado-v31`, ROOT `30970fff…`). Las cuatro páginas HTML y los demás archivos sellados quedan cubiertos solo por el sello del árbol; las etapas que guardan archivos no publicados no pueden recalcularse aquí.
- **Historial de sellos.** El sello del árbol de la versión `v1.7.1`, a la que apunta el DOI, está registrado en
  [`docs/seal-history.json`](docs/seal-history.json), con el motivo de que el sello actual sea distinto.

## Estructura

```text
run_all.py             punto de entrada único: reconstruir -> probar -> verificar
make_provenance.py     checksums nuevos + puente a la cadena sellada
src/                   captura (IBM, AWS), catálogo, modelo de coste, modelo de colas, figuras
configs/               caso, supuestos de carga, diseño técnico, enmiendas, etapas de la cadena
data/precos/api/       43 registros JSON de precio (ruta de API pública)
data/precos/manual/    3 tablas de precio extraídas de páginas públicas
data/evidencia/        4 páginas HTML guardadas, con hash, como evidencia de lo que se sirvió
output/tabelas/        16 archivos CSV, todos regenerados por el código publicado
output/figuras/        5 figuras, redibujadas por src/figuras.py (los bytes dependen de las fuentes; un redibujado puede no pasar el sello)
assets/                banner del README, tarjetas de hallazgos, gráfico y grabación de la demostración (generados por código)
docs/                  decisiones (adr/) y el libro mayor de la cadena
tests/                 99 pruebas: resultados principales, límites conocidos, leyes, determinismo, integridad, números del README
```

## Contribuir, seguridad, licencia

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (informe las
vulnerabilidades en privado) · código bajo [Apache-2.0](LICENSES/Apache-2.0.txt), documentación y salidas derivadas bajo
[CC BY 4.0](LICENSES/CC-BY-4.0.txt); véase el [`NOTICE`](NOTICE) para los términos de los proveedores que se aplican a los
registros de precio capturados.

## Autor

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sitio](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Página de este repositorio](https://ulissesflores.com/es/repositorios/block-storage-tco)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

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

El DOI anterior es el **DOI del concepto**: siempre resuelve a la versión más reciente. Para fijar exactamente el
contenido que usted leyó, cite el DOI de la versión de ese release, que figura en el registro de Zenodo. Metadatos
legibles por máquina: [`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json).

> **Por qué difieren la etiqueta y `main`.** Zenodo acuña el DOI de versión *a partir* del release de GitHub, así que el
> árbol de la etiqueta no puede contener su propio DOI de versión. Cada release va seguido de un commit de relleno que
> registra el identificador recién acuñado en `CITATION.cff`; eso cambia el digest de los metadatos y nada más en los
> resultados ni en la evidencia.

## Referencias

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
