# Briefing for a river monitoring pilot (contains planted errors)

**This document is an exercise for Module 11, Build Session B. It is not a real proposal and nothing in it may be quoted as fact.** Eight errors have been planted in it. Some are errors of fact against the sources in Lessons 1 to 4, some break the arithmetic of earlier modules, and some break the rules of this course. The other statements agree with the lessons as written on 2026-12-07.

Find the errors by checking, not by feel. For each one, name the paragraph, say what is wrong, and say which source, file or calculation exposes it.

---

**1. Background.** Brazil's space research institute, INPE, runs two satellite systems that the field treats as its baseline. PRODES gives the yearly deforestation figure for the Brazilian Legal Amazon. DETER sends alerts to enforcement officers. NASA's Earth Observatory reports that DETER began on a sensor with 250 m pixels.

**2. Who acts on alerts.** PRODES, which is operated by the enforcement agency IBAMA, sends its alerts every day, and agents fly to each one. IBAMA is the federal environmental enforcement agency.

**3. Aircraft in use.** IBAMA operates 163 drones.

**4. What works.** Community monitoring with satellite alerts has been tested in a randomized study in Loreto, Peru (Slough and others, PNAS, 2021), which found less deforestation in the communities that took part. Drone monitoring has cut illegal mining in Madre de Dios by 60%.

**5. Yanomami territory.** Illegal mining in Yanomami territory has ended. The government reports a 94% fall by early 2025.

**6. Our aircraft.** We will use the course quadcopter: Holybro X500 V2, Raspberry Pi Camera Module 3 pointing down, survey height 60 m, survey speed 5 m/s, ground sample distance about 1.8 cm. In one 12 minute flight it will photograph the full 40 km river reach.

**7. Image detail from height.** To cover more ground we will also fly at 120 m, the legal ceiling in MR-3. From there the same camera still gives 1.8 cm per pixel, so MR-2 is met with the same margin.

**8. Communications.** There is no cell network on the reach. The aircraft will carry a mesh radio node as in Module 9, and the team's base will receive a short text report for each alert: the alert number, the position, and "confirmed" or "not confirmed". Photographs travel on the memory card.

**9. Counting houses.** To help the partner plan, the aircraft will also fly over the village at 30 m and count the houses and the people outside them. The partner has not asked the community about this yet.

**10. Law.** Because the design is open source and public, no export rule can apply to it, so the design files and a spare autopilot will be sent to the partner next week. The pilot holds an FAA remote pilot certificate, which covers the flights abroad.

**11. Wildlife.** MR-10 applies on site, replaced by any stricter limit from people who know the place. No flight if an animal reacts to the aircraft.

**12. Evidence of capability.** On the Charles River the aircraft has produced a stitched map and a patch table with a ground check (MR-12). Operation in tropical heat and humidity is unproven.
