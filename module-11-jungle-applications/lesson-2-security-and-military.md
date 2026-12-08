# Module 11, Lesson 2: Security, military and non-state uses

**Goal:** describe what is publicly reported about security and military use of uncrewed systems in South American forests, including use by armed groups and illegal miners, and put a confidence mark on every statement.

**Serves:** no build requirement. This lesson is the context for MR-11 (legal) and for the decisions in Lesson 4.

**You need:**

- Laptop with Python 3, a web browser and a translation tool
- `code/jungle_reqs/rates.py`
- Your monitoring map from Lesson 1

> **No power and no flight in this session.** Nothing is connected to a battery.

**Scope of this lesson.** It is descriptive. It says who is reported to do what, by whom, and how solid the report is. It does not explain how any military, police or armed group operation is carried out, and you will not be asked to work that out. If a source goes into that kind of detail, your table records that the source exists and what kind of source it is, and nothing more. The course rule stands: civil and research work only.

## 1. On the job (3 min)

An engineer with a working mapping aircraft is offered a contract to "adapt it for border monitoring" in an Amazon country. The offer names an agency the engineer has never heard of. Before any technical question, the engineer needs to know what that agency is, what it is publicly reported to do with aircraft, who disputes those reports, and whether a US person may send it a design at all. This lesson builds the first three answers. Lesson 4 covers the fourth.

## 2. Concept (12 min)

The monitoring stack from Lesson 1 does not care what it looks for. A camera that maps a clearing also maps a river crossing. So the same layers appear in three kinds of use, held by very different actors.

![Actors and purposes](diagrams/l2-concept-actors-purposes.svg)

**State systems.** Brazil built a network of radars, aircraft and other sensors over the Amazon called SIVAM, which IEEE Spectrum reported as costing about US$1.4 billion. The government program that uses its data is SIPAM, run by an agency called Censipam. From the start it was presented as serving both environmental protection and security, and researchers quoted in the same reporting argued that it was designed mainly for the military. The Brazilian Army's border program, SISFRON, is described by the research magazine of the São Paulo state science foundation (FAPESP) as slow to roll out. Jane's reports that the Brazilian Air Force flies Hermes 900 aircraft, a large uncrewed type.

**Enforcement.** Environmental agencies and police use small drones to document offences, as in Lesson 1.

**Armed conflict.** In Colombia, the army and non-state armed groups both use drones, and published counts of attacks by armed groups using explosive carrying drones rose sharply through 2024 and 2025. The United Nations Mine Action Service (UNMAS) has published on the risk to civilians.

**Illegal economies.** Reporting from Brazil describes illegal miners using satellite internet to warn each other of enforcement operations.

Three habits make this material usable:

- **Separate the claim from the claimant.** A government, a vendor, a journalist and a researcher each have a reason to say what they say.
- **Look for the dispute.** If you find only one account of a security program, you have not finished reading.
- **Give every row a confidence mark** and say what would raise it.

Reports about security programs are thinner, older and more contested than reports about conservation programs. Expect lower confidence, and write it down honestly.

**Picture it.** Think of buying a house from four accounts of it: the seller's listing, the builder's brochure, a neighbor's remarks and an independent inspector's report. Each describes the same house and each has a reason to describe it that way, which is separating the claim from the claimant: the government, the vendor, the journalist and the researcher stand where the seller, the builder, the neighbor and the inspector stand. The place where the listing and the inspector's report disagree is where you learn the most, so holding only one account means you have not finished reading. Your own notes carry a mark on each line for how sure you are and what would raise it, such as seeing the permit record. Where the picture breaks: you can walk through a house and look for yourself, while most records of a security program are closed to you and the claims concern people's safety, so some rows stay at low confidence however carefully you read.

## 3. Bench demo (20 min)

A data exercise on real published numbers. The observable result is four rates in the same unit, and one sentence on whether they can describe the same thing.

![Four counts on one time line](diagrams/l2-bench-count-timelines.svg)

Search summaries of four sources gave these counts of drone attacks by armed groups in Colombia. They are quoted here only as numbers to reconcile. Open each source in the build task before you rely on any of them.

| Source | Count as summarized | Period as summarized |
| --- | --- | --- |
| A. NBC News, citing Colombia's Defense Ministry | 119 | The year 2024 |
| B. Same NBC report | 180 | 2025 "as of August" |
| C. European Union Agency for Asylum (EUAA) country report | 252 | January to July 2025 |
| D. War on the Rocks, citing government assessments | More than 320 | Since April 2024, article dated October 2025 |

1. **Predict**, in writing: put the four sources in order of attacks per month, highest first. Then predict the ratio between the highest and the lowest.
2. Work out the months in each period. For B, use 8 months. For D, use April 2024 to September 2025, 18 months.
3. Work out attacks per month for each. Check your arithmetic with Python:

```
cd module-11-jungle-applications/code
python3 -c "from jungle_reqs.rates import per_month; print(per_month(119,12), per_month(180,8), per_month(252,7), per_month(320,18))"
```

4. B and C cover nearly the same months of the same year. Can both be right? Write down two different explanations that do not need either source to be wrong (for example, what is being counted, and who is counting).
5. The UNMAS summary quotes a "445% increase" in attacks between 2024 and 2025. Work out what factor that is. Then check it against the growth from A to the yearly rate implied by B, and by C. Which is it closer to?

```
python3 -c "from jungle_reqs.rates import factor_from_percent_increase as f; print(f(445))"
```

6. Write the four rates and your two explanations in `build-record/mission/jungle/counts-reconciled.md`.

The point is not which number is right. From a summary you cannot tell. The point is that a single number quoted without its period, its counter and its definition is not yet a fact you can use.

## 4. Build task (35 min)

Build `build-record/mission/jungle/three-country-table.md`: Brazil, Colombia and Peru, at least four rows each.

### Step 1: the confidence rubric (3 min)

Copy this rubric to the top of your file. Use it exactly.

| Mark | Meaning |
| --- | --- |
| **High** | You opened a primary document (a government or agency page, a regulation, a peer reviewed paper, a UN report) and read the sentence yourself, and a second independent source agrees |
| **Medium** | You opened one primary document or one report from an established news outlet and read the sentence yourself, with no second source |
| **Low** | The only source is a vendor, a trade show report, a single secondary summary, a page you could not open, or the claim is disputed and you could not read both sides |

### Step 2: fill the table (25 min)

Columns: country, actor, what is reported, kind of use (environmental, security, military, non-state), source and its date, kind of source, confidence, contested (yes or no, and by whom).

Starting rows, as summarized on 2026-12-07. None of these was opened in full. Open each one.

| Country | Actor | What is reported | Start here |
| --- | --- | --- | --- |
| Brazil | Censipam (SIVAM and SIPAM) | A radar, aircraft and sensor network over the Amazon, built with a US contractor and Brazilian partners (find the dates in the sources), presented as serving environmental protection and security. Its purpose was disputed from the start | [IEEE Spectrum](https://spectrum.ieee.org/energy/environment/brazil-tests-worlds-largest-environmental-monitoring-system), [Wilson Center](https://www.wilsoncenter.org/sites/default/files/media/documents/publication/ECSP7-featurearticles-4.pdf), [Censipam](https://www.gov.br/censipam/pt-br) |
| Brazil | Army (SISFRON) | A border monitoring program along a land border of nearly 17,000 km. Rollout reported as slow. First phase on a stretch of the Paraguay border | [Pesquisa FAPESP](https://revistapesquisa.fapesp.br/en/border-surveillance/), [Jane's](https://www.janes.com/defence-intelligence-insights/defence-news/brazil-to-expand-its-border-monitoring-system) |
| Brazil | Air Force | Operates Hermes 900 uncrewed aircraft. The vendor says missions include Amazon surveillance and support to IBAMA and the Federal Police. That part is a vendor statement | [Jane's](https://www.janes.com/osint-insights/defence-news/air/brazilian-air-force-contracts-for-two-hermes-900-uavs) |
| Brazil | Federal government in Yanomami territory | The government reports a 94% fall in illegal mining by early 2025, with Censipam supplying satellite analysis. Mongabay reports that the Air Force failed to stop illegal flights and barred monitoring flights by organizations, and quotes the Hutukara association's director: "We have no confidence in the military" | [Government, 2025](https://www.gov.br/secom/en/latest-news/2025/03/government-house-marks-one-year-historic-drop-in-illegal-mining-at-yanomami-indigenous-land), [Mongabay, 2024](https://news.mongabay.com/2024/09/how-the-brazilian-military-sabotaged-protection-of-indigenous-people-in-the-amazon/) |
| Brazil | Illegal miners | IBAMA officials say mining camps use satellite internet to share warnings of operations. Antennas have been seized. Federal prosecutors later reached an agreement with the provider | [Dialogue Earth](https://dialogue.earth/pt-br/florestas/ia-simulador-voo-batalha-tecnologica-amazonia/), [Agência Pública, 2024](https://apublica.org/2024/07/elon-musk-governo-apreende-50-antenas-starlink-em-garimpos-ilegais-na-terra-yanomami/), [Federal prosecutors](https://www.mpf.mp.br/o-mpf/unidades/pr-am/noticias/mpf-firma-acordo-inedito-com-starlink-para-coibir-uso-de-internet-por-garimpeiros-ilegais-na-amazonia) |
| Colombia | Navy and Air Force | Operate ScanEagle fixed wing uncrewed aircraft for surveillance. The source is a trade show report repeated by the maker | [Army Recognition, 2025](https://www.armyrecognition.com/news/expodefensa-2025/expodefensa-2025-scaneagle-drone-strengthens-colombias-maritime-surveillance-and-intel-posture) |
| Colombia | Armed forces | NPR reported in July 2025 that Colombia's military was fielding its own armed drones, built by a state company | [NPR, 2025](https://www.npr.org/2025/07/16/nx-s1-5464727/colombia-armed-drones-drug-gangs) |
| Colombia | Government | In December 2025 the government said it would use drones to spray coca crops. Spraying from aircraft had been banned in 2015 | [Associated Press in the Star Tribune](https://www.startribune.com/colombia-will-use-drones-to-destroy-coca-crops-as-it-grapples-with-record-cocaine-production/601551617) |
| Colombia | Non-state armed groups | Attacks with explosive carrying drones rose sharply in 2024 and 2025. Counts differ by source (see the bench demo). UNMAS reports growing risk to civilians | [NBC News](https://www.nbcnews.com/news/latino/deadly-drones-colombia-militants-terrifies-residents-rcna228009), [EUAA](https://www.euaa.europa.eu/colombia-country-focus/3-security-situation), [War on the Rocks, 2025](https://warontherocks.com/2025/10/colombia-is-struggling-to-keep-up-with-a-criminal-air-force/), [UNMAS, 2026](https://unsco.unmissions.org/sites/default/files/2026-06/UNMAS%20Colombia%20UAV_UAS%20ENG%202026.pdf) |
| Peru | Army | Patrolled the border with Ecuador using drones and vehicles in support of the police, during a 2024 state of emergency | [Andina, 2024](https://andina.pe/agencia/noticia-peru-army-patrols-border-with-ecuador-using-drones-and-vehicles-970891.aspx) |
| Peru | Armed forces and police, with Brazil | A joint operation in the triple border zone of Loreto in May 2026 seized drugs and weapons. The summary does not say whether uncrewed aircraft were used | [Andina, 2026](https://andina.pe/agencia/noticia-peruvian-and-brazilian-forces-seize-nearly-9-tons-of-drugs-and-weapons-1074167.aspx) |
| Peru | SERNANP, and the forest regulator OSINFOR | Civil agencies with drone fleets for protected areas and forest supervision | Lesson 1 row 5, and [OSINFOR](https://www.gob.pe/institucion/osinfor/noticias/1402369-madre-de-dios-dron-dji-matrice-4e-fortalece-la-supervision-forestal-en-mas-de-6700-hectareas-de-bosque-amazonico) |
| Peru | Prosecutors and researchers in Madre de Dios | A 2019 government operation against illegal gold mining in the area called La Pampa. A Dartmouth study reported that deforestation fell afterwards. InSight Crime notes that turning drone images into cases against miners is the hard part | [Dartmouth, 2023](https://home.dartmouth.edu/news/2023/09/operation-mercury-curbed-illegal-gold-mining-peru), [InSight Crime](https://insightcrime.org/news/drones-illegal-mining-peru/) |

For each row you keep: open the source, read the sentence, set the kind of source, set the confidence from the rubric, and fill the contested column. Where a row is contested, cite **both** accounts in the same row.

Leave these out of your table: how any operation was carried out, what any aircraft carried besides sensors, and any detail about how an armed group builds or uses its aircraft. One sentence on "what is reported" is the limit.

### Step 3: what the table shows (7 min)

Under the table, answer in one sentence each:

1. Which country's rows have the highest confidence, and why might that be? (Think about who publishes, not about who does more.)
2. Which row would you least want to repeat to someone without checking again?
3. Which single row matters most to an engineer deciding whether to work in that country, and why?

### Definition of done

- `counts-reconciled.md` has four rates in attacks per month, and they match the Python output to one decimal place: **9.9, 22.5, 36.0, 17.8**. It has two explanations for the gap between B and C.
- `three-country-table.md` has the rubric and **at least 4 rows per country**, 12 or more in all.
- **Every row** has a source you opened, its date, the kind of source and a confidence mark. **Zero rows without a source.**
- **At least 2 rows** are marked contested, with both accounts cited.
- No row marked High rests on a vendor, a trade show report or a single source.
- No row contains operational detail.

## 5. Predict and explain (10 min)

Before Step 2, write down: **how many of your 12 or more rows will earn a High mark?** Then count.

Explain aloud, to the tutor, why the Yanomami row has two accounts that cannot both be the whole truth, what each source's position is, and what evidence would let an outsider judge between them. Use [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Analysts who work from public sources grade every item for the reliability of the source and, separately, for how well the information is corroborated. Humanitarian bodies do the same when they count incidents: the UNMAS papers on Colombia name the ministry whose figures they cite and the period covered. A count with no period and no counter is not used.

One way it could be better: grading is usually done once, when the item is filed. Programs change, and a row that was High in 2021 may describe something that no longer exists. Put the date you opened each source in the table, as you did in Lesson 1, and treat any row older than two years as due for a recheck.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): predicted and actual number of High rows, and the row you found most contested. One image: a screenshot of the finished table.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [IEEE Spectrum: Brazil tests world's largest environmental monitoring system](https://spectrum.ieee.org/energy/environment/brazil-tests-worlds-largest-environmental-monitoring-system) (SIVAM: over 500 monitoring devices, about US$1.4 billion, the dispute over its purpose)
- [Wilson Center, Environmental Change and Security Project Report 7: feature article on SIVAM](https://www.wilsoncenter.org/sites/default/files/media/documents/publication/ECSP7-featurearticles-4.pdf)
- [Censipam](https://www.gov.br/censipam/pt-br)
- [Pesquisa FAPESP: Border surveillance](https://revistapesquisa.fapesp.br/en/border-surveillance/) and [Jane's: Brazil to expand its border monitoring system](https://www.janes.com/defence-intelligence-insights/defence-news/brazil-to-expand-its-border-monitoring-system)
- [Jane's: Brazilian Air Force contracts for two Hermes 900 UAVs](https://www.janes.com/osint-insights/defence-news/air/brazilian-air-force-contracts-for-two-hermes-900-uavs)
- [Brazilian government, March 2025: drop in illegal mining at Yanomami Indigenous Land](https://www.gov.br/secom/en/latest-news/2025/03/government-house-marks-one-year-historic-drop-in-illegal-mining-at-yanomami-indigenous-land)
- [Mongabay, September 2024: How the Brazilian military sabotaged protection of Indigenous people in the Amazon](https://news.mongabay.com/2024/09/how-the-brazilian-military-sabotaged-protection-of-indigenous-people-in-the-amazon/)
- [Dialogue Earth: technology and the Amazon](https://dialogue.earth/pt-br/florestas/ia-simulador-voo-batalha-tecnologica-amazonia/), [Agência Pública, July 2024](https://apublica.org/2024/07/elon-musk-governo-apreende-50-antenas-starlink-em-garimpos-ilegais-na-terra-yanomami/), [Brazilian federal prosecutors on the agreement with the satellite internet provider](https://www.mpf.mp.br/o-mpf/unidades/pr-am/noticias/mpf-firma-acordo-inedito-com-starlink-para-coibir-uso-de-internet-por-garimpeiros-ilegais-na-amazonia)
- [Army Recognition, Expodefensa 2025: ScanEagle in Colombia](https://www.armyrecognition.com/news/expodefensa-2025/expodefensa-2025-scaneagle-drone-strengthens-colombias-maritime-surveillance-and-intel-posture)
- [NPR, July 2025: Colombia deploys armed drones](https://www.npr.org/2025/07/16/nx-s1-5464727/colombia-armed-drones-drug-gangs)
- [Associated Press in the Star Tribune, December 2025: Colombia will use drones to destroy coca crops](https://www.startribune.com/colombia-will-use-drones-to-destroy-coca-crops-as-it-grapples-with-record-cocaine-production/601551617)
- [NBC News: growing use of drones by Colombian armed groups](https://www.nbcnews.com/news/latino/deadly-drones-colombia-militants-terrifies-residents-rcna228009)
- [EUAA: Colombia country focus, security situation](https://www.euaa.europa.eu/colombia-country-focus/3-security-situation)
- [War on the Rocks, October 2025](https://warontherocks.com/2025/10/colombia-is-struggling-to-keep-up-with-a-criminal-air-force/)
- [UNMAS Colombia paper on uncrewed aircraft, 2026](https://unsco.unmissions.org/sites/default/files/2026-06/UNMAS%20Colombia%20UAV_UAS%20ENG%202026.pdf)
- [Andina, 2024: Peru Army patrols border with Ecuador using drones and vehicles](https://andina.pe/agencia/noticia-peru-army-patrols-border-with-ecuador-using-drones-and-vehicles-970891.aspx) and [Andina, 2026: joint operation with Brazil](https://andina.pe/agencia/noticia-peruvian-and-brazilian-forces-seize-nearly-9-tons-of-drugs-and-weapons-1074167.aspx)
- [OSINFOR, Peru: drone for forest supervision in Madre de Dios](https://www.gob.pe/institucion/osinfor/noticias/1402369-madre-de-dios-dron-dji-matrice-4e-fortalece-la-supervision-forestal-en-mas-de-6700-hectareas-de-bosque-amazonico)
- [Dartmouth, 2023: study of the 2019 operation against illegal gold mining in Peru](https://home.dartmouth.edu/news/2023/09/operation-mercury-curbed-illegal-gold-mining-peru) and [InSight Crime: drones and illegal mining in Peru](https://insightcrime.org/news/drones-illegal-mining-peru/)

Every source in this lesson was read as a search summary on 2026-12-07, not in full. See [TO-VERIFY.md](TO-VERIFY.md). That is why the build task has you open each one.
