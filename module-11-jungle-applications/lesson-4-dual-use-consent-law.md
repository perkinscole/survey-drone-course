# Module 11, Lesson 4: Dual use, consent, data and law

**Goal:** state who else can use the aircraft and the data you would bring to a forest, read the US export rules and one foreign aviation rule at their sources, and write down the questions you must be able to answer before taking work in this area.

**Serves:** MR-10 (wildlife), MR-11 (legal), and JR-9, JR-10 and JR-11 from Build Session A.

**You need:**

- Laptop with a web browser and a translation tool
- Your monitoring map, three country table and `jr-compliance.md`
- 90 minutes without interruption. This is the lesson to do slowly

> **No power and no flight in this session.** Nothing is connected to a battery.

**This lesson is not legal advice.** It shows you where the rules are written and what questions they raise. It does not tell you how any rule applies to your aircraft, your code or your plans. Only a qualified person can do that: an export compliance officer or a lawyer for export questions, and the aviation authority of the country concerned for flight questions. Where this lesson quotes a regulation, the quotation was read at the source on 2026-12-07 and you read it again today.

## 1. On the job (3 min)

A US engineer is invited to bring a survey aircraft and its ground station to a partner group in an Amazon country, and to leave the design files with them. Four people could stop that trip, and none of them is an engineer: a compliance officer who asks what is in the files, a customs officer who asks what is in the case, an aviation official who asks whose rules the flight follows, and a community leader who asks who will see the pictures. The engineer who has an answer for each of them before buying the ticket is the one who gets invited back.

## 2. Concept (12 min)

**Dual use** means that one item serves both a harmless purpose and a harmful one. In this field it is the normal case. The aircraft that maps an illegal mine for a ministry can map a rich river bend for a miner. Your sources already show it: the satellite internet that reaches a monitoring post also warns mining camps of inspections (Lesson 2).

Data has the same property, and it outlives the flight.

![Where the data goes](diagrams/l4-concept-data-path.svg)

Follow one photograph. It is taken over land where people live. It is stored, copied, sent, perhaps published, perhaps handed to a prosecutor, perhaps obtained by someone the community fears. At each step someone decides, and the question is who.

Five hard parts, each documented in your sources:

- **Consent.** The CARE Principles for Indigenous Data Governance (Collective benefit, Authority to control, Responsibility, Ethics) say that Indigenous peoples have rights over data about them and their lands, including free, prior and informed consent to its collection and use. In Ecuador, courts suspended mining concessions because the Cofán of Sinangoe had not been consulted.
- **People in the picture.** A review by Sandbrook (Ambio, 2015) lists possible harms from conservation drones: to safety, privacy, psychological wellbeing and data security. It also notes how little field evidence there was.
- **State capacity.** Evidence does not enforce itself. The Peruvian complaint in Lesson 1 was still at preliminary investigation when reported, and the Yanomami row has two conflicting accounts of what the state did.
- **Armed actors.** Where armed groups fly drones (Lesson 2), an unknown aircraft overhead is not a neutral sight.
- **Dependence.** InSight Crime notes that nearly all the equipment and training for Indigenous monitoring has come from outside groups.

Then the law. Two US systems control exports: the **ITAR** (State Department, for defense articles on the US Munitions List) and the **EAR** (Commerce Department, for most other items). Both can apply to hardware, software and technical information, and both treat giving controlled information to a foreign person as an export, even inside the United States. And flying in another country means that country's aviation, radio and wildlife rules. Your FAA certificate is a US document.

**Picture it.** Think of a surveyor invited into a family's house to photograph storm damage for a repair. The photographs show the damage and also every room, door and valuable, so the same pictures serve the repair and would serve someone planning a break-in, which is dual use. Once they are sent to an office, an insurer and a contractor, each copy sits with someone who decides again who sees it, and the family cannot call the copies back, which is the data path in the diagram. Consent is what is agreed before the first photograph: what may be taken, who gets copies and who can order them deleted. Where the picture breaks: one household can say yes or no for itself, while under the CARE Principles authority over data belongs to a people and its own governing bodies, so one person's yes is not consent, and the picture has no counterpart for export law.

## 3. Bench demo (20 min)

A reading exercise at the source. The observable result is a sheet with six phrases copied word for word from the regulations, each with its section number.

Open the Electronic Code of Federal Regulations at [ecfr.gov](https://www.ecfr.gov/). Title 22 holds the ITAR (parts 120 to 130). Title 15 holds the EAR (parts 730 to 774). If a direct link below fails, choose the title on the home page and type the section number.

Create `build-record/mission/jungle/export-reading-sheet.md` and copy the exact words that answer each question.

| # | Open | Find and copy |
| --- | --- | --- |
| 1 | [22 CFR 120.50](https://www.ecfr.gov/current/title-22/section-120.50) "Export" | Paragraph (a)(2): the kind of export that involves no shipment at all |
| 2 | [22 CFR 120.33](https://www.ecfr.gov/current/title-22/section-120.33) "Technical data" | Paragraph (a)(1): the list of forms that technical data can take |
| 3 | Same section | Paragraph (b): the kinds of information the definition leaves out |
| 4 | [22 CFR 121.1](https://www.ecfr.gov/current/title-22/section-121.1), Category VIII, paragraph (a) | The item that names unmanned aerial vehicles, and the two words that decide whether an aircraft falls under it |
| 5 | [15 CFR 734.7](https://www.ecfr.gov/current/title-15/section-734.7) "Published" | Paragraph (a)(4): what it says about posting on the internet. Then read paragraphs (b) and (c): what does it say remains controlled? |
| 6 | [15 CFR part 774, Supplement No. 1](https://www.ecfr.gov/current/title-15/part-774), entry 9A012 | The opening words of item "a", which say what kind of flight the entry is about, and the endurance figure that divides a.1 from a.2 |

Then, under the six phrases, write three **questions** in your own words, and stop there. Do not write answers.

1. A question about your aircraft and entry 9A012.
2. A question about your public build record and the word "published".
3. A question about handing design files or software to a partner abroad, or to a visitor who is not a US person.

Finally, read the first paragraph of [22 CFR 120.12](https://www.ecfr.gov/current/title-22/section-120.12) and of [15 CFR 748.3](https://www.ecfr.gov/current/title-15/section-748.3). Each describes an official way to ask the government what an item is. Write one line: who would you ask to help you use them?

Why stop at questions: classification turns on defined terms such as "specially designed", on every component in the item, and on where it is going and to whom. Entry 9A012 was revised twice in 2026. A guess that is wrong in either direction can hurt you or your partner.

## 4. Build task (35 min)

### Step 1: one foreign rule, read at the source (8 min)

Pick Brazil. Open the drone pages of the civil aviation agency, [ANAC](https://www.gov.br/anac/en/topics/drones), and its [questions and answers page](https://www.gov.br/anac/en/faq-drones). In `build-record/mission/jungle/foreign-rules-notes.md` write what the pages say today about each of these, with the date printed on the page:

1. The name of the rule that covers civil drones, and the two other agencies whose rules sit beside it (one for airspace, one for radio equipment).
2. Whether and how an aircraft must be registered.
3. What the page says about autonomous operation. Note the page date: a summary of this page, last changed in 2018, said autonomous operations were prohibited. Find out whether that is still what it says.
4. Anything about operators from other countries.
5. One thing the page does not tell you that you would need to know.

Add two lines of your own: which radio on your aircraft would need a check with the radio regulator, and who gives permission to fly in a protected area or an Indigenous territory. If the pages do not say, write "not found, ask".

### Step 2: a written position on one real dilemma (17 min)

Choose **one**. Each comes from your own tables.

- **A. Two accounts.** The government reports a 94% fall in illegal mining in Yanomami territory. Mongabay reports that the Air Force did not stop illegal flights and barred monitoring flights by organizations, and that the Hutukara association says it has no confidence in the military. The association has trained its own youth as drone operators. An outside engineer is asked to help that community program. Should the engineer agree, and on what conditions?
- **B. Evidence that goes nowhere.** Drone images are filed with a prosecutor and the case stays at preliminary investigation. Agência Pública reported that of 14 fines for clearing forest with herbicide sprayed from aircraft, 3 had been paid. If images rarely lead to enforcement, and collecting them puts monitors in view of the people they photograph, is the flight worth making?
- **C. Whose study.** A randomized study found that alerts and training reduced deforestation in Indigenous communities in Peru. One criticism reported with it is that none of the authors was Peruvian. You have a method and a result from the Charles River. What would have to be true of a study abroad for you to put your name on it?
- **D. The same tool on both sides.** A long range link or a longer endurance airframe would help a community program. Reporting shows the other side adopts useful technology too. Does publishing your design openly do more good than harm, and who should decide?

Write `build-record/mission/jungle/position.md`, **300 to 400 words**:

1. State the dilemma in two sentences, with its sources.
2. State your position in one sentence.
3. Give your two strongest reasons, each tied to a source.
4. State the strongest argument against you, from a source that disagrees or from the people affected, as fairly as you can.
5. Say what fact, if you learned it, would change your mind.

### Step 3: the personal checklist (10 min)

Write `build-record/mission/jungle/before-i-say-yes.md`: the questions you would need answered before taking any work in this area. At least **12 questions**, at least **2 under each heading**, and beside each one **who can answer it**.

| Heading | Starter question (write your own as well) |
| --- | --- |
| People and consent | Who decided this flight should happen, and can I see that decision in writing from the community itself? |
| Data | Who holds the only copies, who may see them, and when are they deleted? |
| Safety of people | Who is put at risk if the aircraft is seen, lost or captured, and have they accepted that risk? |
| Law, here and there | Has a qualified person checked the export rules for every item and file I would take or send? |
| Who is paying and why | Who funds this, what do they get, and would I be comfortable if the funder's name were public? |
| Engineering honesty | Which of the claims being made about my aircraft are demonstrated, and which are unproven (your `jr-compliance.md`)? |

End the file with one line: the kind of work in this field you would not take, whatever the answers.

### Definition of done

- `export-reading-sheet.md` has **six phrases copied word for word**, each with its section number and today's date, **three questions with no answers**, and the name or role of the person you would ask.
- `foreign-rules-notes.md` has the five items, each with the page date, and "not found, ask" wherever the page was silent.
- `position.md` is **300 to 400 words**, cites **at least 3 sources**, and one of them is the argument against you.
- `before-i-say-yes.md` has **at least 12 questions** under the six headings, each with who can answer it, and the closing line.

## 5. Predict and explain (10 min)

Before the bench demo, write down your answer to this: **"My build record is public on the internet. Does that settle the export question for my design?"** Write yes or no and one sentence. After the bench demo, read your sentence again. Write what the text of 15 CFR 734.7 and 22 CFR 120.34 made you less sure of. You are not expected to reach an answer. You are expected to find the right question.

Then explain your position on the dilemma aloud to the tutor, who will argue the other side. Use [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Universities review research that involves people before it starts, through an ethics board, and large organizations have an export compliance office that reviews what leaves the country. For conservation drones there is published guidance: a University of Bristol policy briefing sets out guidelines for responsible drone use by environmental and conservation organizations, following the concerns Sandbrook raised.

One way it could be better: these reviews happen once, at the start, in the engineer's country. The people under the flight path are seldom in the room, and conditions on the ground change. A standing agreement that the community can stop the flights and recall the data at any time, written before the first flight and tested once on purpose, would put the control where the CARE Principles say it belongs.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the dilemma you chose, your position in ten words, and the fact that would change your mind. One image: a screenshot of your reading sheet.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [22 CFR 120.50, Export](https://www.ecfr.gov/current/title-22/section-120.50), [22 CFR 120.33, Technical data](https://www.ecfr.gov/current/title-22/section-120.33), [22 CFR 120.34, Public domain](https://www.ecfr.gov/current/title-22/section-120.34), [22 CFR 121.1, the United States Munitions List](https://www.ecfr.gov/current/title-22/section-121.1), [22 CFR 120.12, Commodity jurisdiction determination requests](https://www.ecfr.gov/current/title-22/section-120.12) (ITAR, read through the eCFR on 2026-12-07, text current to 2026-12-01)
- [15 CFR 734.13, Export](https://www.ecfr.gov/current/title-15/section-734.13), [15 CFR 734.7, Published](https://www.ecfr.gov/current/title-15/section-734.7), [15 CFR part 774, the Commerce Control List, entry 9A012](https://www.ecfr.gov/current/title-15/part-774), [15 CFR 748.3, Classification requests and advisory opinions](https://www.ecfr.gov/current/title-15/section-748.3) (EAR, read through the eCFR on 2026-12-07, text current to 2026-12-03)
- [Federal Register, 14 August 2026: Streamlining Export Controls for Drone Exports](https://www.federalregister.gov/documents/2026/08/14/2026-16628/streamlining-export-controls-for-drone-exports) and [21 January 2026](https://www.federalregister.gov/documents/2026/01/21/2026-01059/streamlining-export-controls-for-drone-exports) (the two 2026 revisions of entry 9A012)
- [ANAC: Drones](https://www.gov.br/anac/en/topics/drones) and [ANAC: questions and answers on drones](https://www.gov.br/anac/en/faq-drones)
- [Carroll and others, 2020: The CARE Principles for Indigenous Data Governance, Data Science Journal](https://www.doi.org/10.5334/DSJ-2020-043)
- [Sandbrook, 2015: The social implications of using drones for biodiversity conservation, Ambio](https://link.springer.com/article/10.1007/s13280-015-0714-0)
- [University of Bristol: Responsible drone use in biodiversity conservation, guidelines](https://www.bristol.ac.uk/policybristol/policy-briefings/conservation-drones-guidelines/)
- [Amnesty International, 2022: Ecuador, Constitutional Court ruling](https://www.amnesty.org/en/documents/amr28/5233/2022/en/)
- [InSight Crime: Indigenous monitoring and technology in the Amazon](https://insightcrime.org/?p=192480)
- [Agência Pública, 2021: herbicide sprayed over the Amazon to speed deforestation](https://apublica.org/2021/11/fazendeiros-jogam-agrotoxico-sobre-amazonia-para-acelerar-desmatamento/)
- The sources for the Yanomami, Peru and satellite internet rows are listed in Lessons 1 and 2

The US regulations were read in full at the source on 2026-12-07. Everything else in this lesson was read as a search summary. See [TO-VERIFY.md](TO-VERIFY.md). Nothing here is legal advice.
