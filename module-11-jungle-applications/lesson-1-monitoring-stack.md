# Module 11, Lesson 1: Who watches the forest, and with what

**Goal:** place satellites, aircraft, ground sensors and patrols on one picture, work out what each can see, and build a sourced one page map of who monitors what in South American forests.

**Serves:** MR-1 and MR-2 (what size of thing a sensor can resolve), MR-12 (data that someone can act on). No requirement changes.

**You need:**

- Laptop with Python 3, a web browser and a translation tool for Portuguese and Spanish pages
- `code/jungle_reqs/detect.py`
- Your camera sheet from Module 2 Lesson 2 (`build-record/mission/camera-sheet.md`)
- A new folder: `build-record/mission/jungle/`

> **No power and no flight in this session.** Nothing is connected to a battery.

**How to read the sources in this module.** When this lesson was written (2026-12-07), most of the pages cited could only be read as search summaries. [TO-VERIFY.md](TO-VERIFY.md) says which. Treat every statement below that names a state or an organization as "reported by the named source, not yet opened by you". Opening them is the build task.

## 1. On the job (3 min)

A river conservation group asks an engineer for "a drone to find illegal clearing". The engineer who knows the field asks a different question first: what already finds clearings here, how small, how often, and what happens after an alert? In most of the Amazon basin a satellite system already answers the first question. The gap is usually the step after it, and that decides what aircraft is worth building.

## 2. Concept (12 min)

Forest monitoring is a **stack** of layers. Each layer trades coverage for detail.

![The monitoring stack](diagrams/l1-concept-monitoring-stack.svg)

**Satellites** cover a whole basin and come back on a schedule. Brazil's space research institute, INPE, runs two systems that the rest of the field treats as the baseline. **PRODES** gives the yearly deforestation figure. **DETER** sends alerts to enforcement officers. NASA's Earth Observatory reports that DETER began on a sensor with 250 m pixels, which could only pick out clearings above about 25 hectares, and later moved to finer satellite data. Optical satellites are blocked by cloud. **Radar** satellites are not: NASA describes a tool called RAMI, led by the Peruvian group Conservación Amazónica (ACCA), that uses radar to flag possible new gold mining in southeastern Peru through cloud.

**Aircraft**, crewed and uncrewed, see far less ground and far more detail. Their reported job is rarely discovery. It is **verification**: go to the place an alert points at and bring back images that a prosecutor, a court or a community assembly will accept. ACCA's monitoring project (MAAP report 126) describes drone images filed as evidence with an environmental prosecutor in Peru.

**Ground sensors** stay in one place and listen or watch all day: camera traps, and sound recorders such as the solar powered units that the group Rainforest Connection says it places in the canopy to detect chainsaws.

**Patrols** are people. They are the only layer that can ask questions, and the layer most at risk.

Three ideas hold the stack together:

- **Detection threshold:** the smallest thing a layer can show. It follows from pixel size, the same arithmetic as your ground sample distance (GSD, the ground width one pixel covers).
- **Revisit:** how often a layer looks at the same place.
- **Latency:** the time from the event to a person who can act holding the evidence.

Many organizations use the stack: space agencies, enforcement agencies (in Brazil, IBAMA), park services, universities, conservation groups, and Indigenous organizations that run their own monitoring. The same picture also describes surveillance of borders and rivers, which is Lesson 2.

Your aircraft is one box in this picture. It flies at 60 m and gives 1.8 cm pixels over 3 hectares. Its natural job is the verification step.

**Picture it.** Think of one farm seen three ways. From an airliner window you see every field in the county at once but cannot tell a tractor from a shed, which is the satellite layer: wide coverage with a coarse detection threshold. From a ladder at the edge of one field you can count the rows but see only that field, which is the aircraft, and a person who stands in the field all day and can talk to the neighbors is the ground sensor and the patrol. Revisit is how often the airliner passes over, and latency is how long the photo from its window takes to reach someone who can walk to the field. Where the picture breaks: a passenger can choose where to look and for how long, while a satellite's pixel size and pass times are fixed and cloud can blank an optical one entirely, and the picture says nothing about who holds each layer or why.

## 3. Bench demo (20 min)

A data exercise. The observable result is a table of numbers you predicted first.

### Stage 1: one clearing, four sensors (12 min)

![Pixels across a one hectare clearing](diagrams/l1-bench-pixel-vs-clearing.svg)

1. A square clearing of 1 hectare is 100 m on a side. **Predict**, in writing, how many pixels span it for each of these, before you run anything:
   - a sensor with 250 m pixels (the early DETER figure reported by NASA)
   - a sensor with 30 m pixels
   - a sensor with 10 m pixels
   - your own camera at 60 m (line 1 of your camera sheet)
2. Also predict: how many hectares does one 250 m pixel cover?
3. Run:

```
cd module-11-jungle-applications/code
python3 jungle_reqs/detect.py 1 coarse=250 medium=30 fine=10 aircraft=0.0177
```

4. Compare. The 250 m sensor gives 0.4 pixels across: the clearing is smaller than one pixel. This is why the reported threshold for that sensor is tens of hectares, not one.
5. Run it again for a 25 hectare clearing. Count the pixels across for the coarse sensor. Write one sentence on why "about two pixels across" is a believable floor for detection.

### Stage 2: your aircraft on the same scale (8 min)

1. Your survey covers up to 3 hectares per flight (MR-4). Work out by hand how many flights it takes to photograph one 250 m satellite pixel completely. (One pixel is 6.25 hectares.)
2. Work out how many of your pixels lie along one side of a single 30 m satellite pixel.
3. Write both numbers in `build-record/mission/jungle/stack-arithmetic.md`, with one sentence: which layer should find the clearing, and which should prove what it is?

## 4. Build task (35 min)

Build `build-record/mission/jungle/monitoring-map.md`: one page that says who monitors what, at which layer, with what, and how you know.

### Step 1: open the sources (20 min)

Start from the table below. Each row is a claim as reported in a search summary on 2026-12-07. Row 3 was read in full at nasa.gov. For each row:

1. Open the link. If the page is in Portuguese or Spanish, translate it.
2. Find the publication date of the page. Write it down.
3. Find the sentence that supports the claim. If the page says something different, write what it says. If the page does not open, write "could not open" and search for the title.
4. Mark the row: **confirmed**, **corrected** (and how), or **could not open**.

| # | Layer | Who | Claim as summarized | Start here |
| --- | --- | --- | --- | --- |
| 1 | Satellite | INPE (Brazil) | PRODES has given yearly deforestation rates for the Brazilian Legal Amazon since 1988. DETER has sent alerts since 2004 | [NASA Earth Observatory](https://earthobservatory.nasa.gov/images/145988/tracking-amazon-deforestation-from-above), [INPE](https://www.gov.br/inpe/en/programs/amazonia1/uses-and-applications) |
| 2 | Satellite | INPE | DETER first used 250 m data and could only see clearings above 25 hectares. Newer data brought the threshold down to about 3 hectares. Both systems are hampered by cloud | Same NASA page, and [Diniz and others, 2015](https://doaj.org/article/aa56e3d57fc94c81ada8d2177723c3a9) |
| 3 | Satellite radar | ACCA, with NASA's SERVIR program | The RAMI tool uses radar from the Sentinel-1 satellite, which passes through cloud, to flag possible gold mining in the Peruvian Amazon | [NASA, 2021](https://www.nasa.gov/missions/servir/teaming-up-to-track-illegal-amazon-gold-mines-in-peru) (read in full) |
| 4 | Aircraft | IBAMA (Brazil's federal environmental enforcement agency) | In January 2025 the government said IBAMA had 163 drones and 192 trained operators | [Brazilian government news, 2025](https://www.gov.br/secom/en/latest-news/2025/01/ibama-expands-air-fleet-to-combat-mining-and-forest-fires) |
| 5 | Aircraft | SERNANP (Peru's protected areas service) | 86 drones across 77 protected areas, 80 of them multirotors and 6 fixed wing aircraft that take off vertically | [El Peruano](https://elperuano.pe/noticia/268880-reserva-nacional-tambopata-lidera-la-vigilancia-con-drones-en-la-amazonia-peruana) |
| 6 | Aircraft | ACCA and forest concession holders (Peru) | Drone images of illegal logging and mining were filed as evidence with the environmental prosecutor in Madre de Dios. The case was still at preliminary investigation when reported | [MAAP 126](https://www.maaproject.org/drones-peru) |
| 7 | Aircraft and patrol | Uru-Eu-Wau-Wau people with the Kanindé association and WWF-Brazil | Since 2019, Indigenous monitors trained with drones have documented illegal clearing. WWF reports truck seizures that followed | [WWF](https://www.worldwildlife.org/stories/how-one-indigenous-community-uses-high-tech-tools-to-defend-its-territory), [CNN, 2020](https://amp.cnn.com/cnn/2020/09/01/americas/amazon-drones-brazil-deforestation-cte-spc-intl) |
| 8 | Aircraft and patrol | Hutukara Yanomami Association (Brazil) | Workshops from 2022 to 2024 trained Yanomami and Ye'kwana youth as drone operators to watch a territory of about 10 million hectares | [Mongabay, 2025](https://news.mongabay.com/2025/02/yanomami-youth-turn-to-drones-to-watch-their-amazon-territory/) |
| 9 | Satellite alert plus patrol | Rainforest Foundation US and Indigenous communities in Loreto, Peru | A randomized study (Slough and others, PNAS, 2021) gave 36 communities satellite alerts, phones and training. Deforestation fell compared with control communities. Summaries quote a 52% drop in the first year | [Rainforest Foundation US](https://rainforestfoundation.org/indigenous-communities-in-the-peruvian-amazon-equipped-with-remote-sensing-technology-can-reduce-deforestation-study-finds/), [Global Forest Watch](https://www.globalforestwatch.org/blog/people/indigenous-forest-monitors-reduce-deforestation) |
| 10 | Aircraft and patrol | Cofán community of Sinangoe (Ecuador) | Community guards flew a drone over the Aguarico River to document mining. Courts suspended 52 mining concessions for lack of consultation | [Amazon Frontlines](https://www.amazonfrontlines.org/chronicles/reasons-kofan-victory/), [Mongabay, 2019](https://news.mongabay.com/2019/02/ecuadors-indigenous-cofan-hail-court-ordered-end-to-mining-on-their-land/), [Amnesty International, 2022](https://www.amnesty.org/en/documents/amr28/5233/2022/en/) |
| 11 | Ground sensor | Rainforest Connection | Solar powered sound recorders in the canopy detect chainsaws and send alerts. Sites include Pará, Brazil | [Rainforest Connection](https://rfcx.org/guardian) (the organization's own page) |
| 12 | Aircraft and ground sensor | XPRIZE Rainforest teams | In the 2024 finals in Amazonas, Brazil, teams had 24 hours to survey 100 hectares of forest and 48 hours to report. The winning team lowered sensors into the canopy by drone | [XPRIZE](https://www.xprize.org/news/xprize-rainforest-names-limelight-rainforest-winner-of-biodiversity-tech-competition), [Mongabay, 2024](https://news.mongabay.com/2024/11/five-year-rainforest-tech-competition-culminates-with-four-winners/) |
| 13 | Aircraft | The research team named in the paper (read the author list and write it here) | Drones counted river dolphins along 80 km of the Juruá River in Brazil. The paper reports that the aerial counts were more accurate than human observers and that the dolphins showed no sign of disturbance | [Oryx paper](https://cambridge.org/core/services/aop-cambridge-core/content/view/S0030605319000279) |
| 14 | Satellite | INPE fire program | INPE publishes satellite fire hotspot data. A hotspot is a point detection. Burned area is worked out later by other methods | [Brazilian government data service](https://www.gov.br/pt-br/servicos/obter-dados-de-queimadas) |

You need at least **10 rows** in your map. Drop the rows you cannot open and say so.

### Step 2: add what the table does not say (10 min)

Add three columns to your map and fill them for every row you kept:

- **Published** (date of the page) and **Opened** (today's date).
- **Who says so:** the organization itself, a government, a journalist, or a peer reviewed paper. A program described only by the group that runs it or sells it is weaker evidence than one described by an outsider.
- **Course module:** which module of this course holds the engineering. Use: Module 2 (sensing), Module 6 (survey method), Module 8 (airframe), Module 9 (radio where there is no network), Module 10 (flight under canopy).

### Step 3: one paragraph (5 min)

Under the table, write five sentences: which layer finds things, which layer proves things, which layer acts, which rows have a non-government actor, and which single row is closest to what you did on the Charles River.

### Definition of done

- `stack-arithmetic.md` holds your predictions and the computed values. The coarse sensor row reads **0.4 pixels** across a 1 hectare clearing, and one 250 m pixel reads **6.25 hectares**.
- `monitoring-map.md` fits on one page and has **at least 10 rows**. Every row has a link you opened, a publication date, the date you opened it, a status and a "who says so" entry. **Zero rows without a date.**
- The map covers **at least 3 layers** and **at least 4 kinds of actor** (for example space agency, enforcement agency, conservation group, Indigenous organization).
- Any row you corrected says what the summary got wrong.

## 5. Predict and explain (10 min)

Before Step 1, write down one number: **of the 14 rows, how many will you mark "confirmed" with no correction?** After Step 1, count. The difference is a measurement of how far to trust a summary, including this lesson's.

Then explain aloud, to the tutor, why a group that already receives satellite alerts might still want an aircraft, and what the aircraft must deliver that the satellite cannot. Use [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Monitoring groups publish their method with each alert product: the sensor, the pixel size, the smallest area mapped, and the date of the image. ACCA's MAAP reports follow this pattern, and NASA's description of RAMI names the satellite and the kind of radar. An enforcement body can then decide how much weight an alert will carry.

One way it could be better: alert systems report what they found, and seldom what they miss. A clearing under cloud, or below the threshold, leaves no trace in the product. A drone or patrol program that logged "we went to a random place with no alert and found this" would measure the miss rate. Your Module 6 ground check did the same thing for your patch table.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): how many of the 14 rows you predicted would be confirmed, how many were, and the one correction that surprised you. One image: a screenshot of your finished monitoring map.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA Earth Observatory: Tracking Amazon Deforestation from Above](https://earthobservatory.nasa.gov/images/145988/tracking-amazon-deforestation-from-above) (PRODES, DETER, the 250 m and 25 hectare figures, alert timing)
- [INPE: Amazonia-1, uses and applications](https://www.gov.br/inpe/en/programs/amazonia1/uses-and-applications)
- [Diniz and others, 2015, DETER-B, IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing](https://doaj.org/article/aa56e3d57fc94c81ada8d2177723c3a9)
- [NASA: Teaming up to Track Illegal Amazon Gold Mines in Peru, 2021](https://www.nasa.gov/missions/servir/teaming-up-to-track-illegal-amazon-gold-mines-in-peru) (read in full on 2026-12-07)
- [Brazilian government: Ibama expands air fleet, January 2025](https://www.gov.br/secom/en/latest-news/2025/01/ibama-expands-air-fleet-to-combat-mining-and-forest-fires)
- [El Peruano: Tambopata National Reserve and drone surveillance](https://elperuano.pe/noticia/268880-reserva-nacional-tambopata-lidera-la-vigilancia-con-drones-en-la-amazonia-peruana)
- [MAAP 126: Drones and Legal Action in the Peruvian Amazon](https://www.maaproject.org/drones-peru)
- [WWF: How one Indigenous community uses high tech tools to defend its territory](https://www.worldwildlife.org/stories/how-one-indigenous-community-uses-high-tech-tools-to-defend-its-territory)
- [CNN, 2020: drones and deforestation in Brazil](https://amp.cnn.com/cnn/2020/09/01/americas/amazon-drones-brazil-deforestation-cte-spc-intl)
- [Mongabay, 2025: Yanomami youth turn to drones to watch their Amazon territory](https://news.mongabay.com/2025/02/yanomami-youth-turn-to-drones-to-watch-their-amazon-territory/)
- [Rainforest Foundation US: news release on the PNAS study](https://rainforestfoundation.org/indigenous-communities-in-the-peruvian-amazon-equipped-with-remote-sensing-technology-can-reduce-deforestation-study-finds/) and [Global Forest Watch](https://www.globalforestwatch.org/blog/people/indigenous-forest-monitors-reduce-deforestation)
- [Amazon Frontlines: reasons for the Kofan victory](https://www.amazonfrontlines.org/chronicles/reasons-kofan-victory/), [Mongabay, 2019](https://news.mongabay.com/2019/02/ecuadors-indigenous-cofan-hail-court-ordered-end-to-mining-on-their-land/), [Amnesty International, 2022](https://www.amnesty.org/en/documents/amr28/5233/2022/en/)
- [Rainforest Connection: Guardian](https://rfcx.org/guardian)
- [XPRIZE Rainforest winner announcement](https://www.xprize.org/news/xprize-rainforest-names-limelight-rainforest-winner-of-biodiversity-tech-competition) and [Mongabay, 2024](https://news.mongabay.com/2024/11/five-year-rainforest-tech-competition-culminates-with-four-winners/)
- [Oliveira-da-Costa and others, Oryx: effectiveness of unmanned aerial vehicles to detect Amazon dolphins](https://cambridge.org/core/services/aop-cambridge-core/content/view/S0030605319000279)
- [Brazilian government: fire data service](https://www.gov.br/pt-br/servicos/obter-dados-de-queimadas)

Only the NASA SERVIR page was read in full on 2026-12-07. Every other source here was read as a search summary. See [TO-VERIFY.md](TO-VERIFY.md).
