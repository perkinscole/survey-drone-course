# Pre-publication checklist

Work through this before the repository, the report or any video becomes public. Mark each line done, open or not applicable. **Zero open lines before anything is published.** Git keeps history, so do this before the first public push.

## 1. Agreement

- [ ] The owner of the launch spot has said in writing whether the site may be named or shown: name, coordinates, photos, map.
- [ ] If they asked for privacy, you asked them before adding any patch to the iNaturalist project, because those records are public.
- [ ] Everyone who appears or is named has agreed, or has been removed.

## 2. Site location (only if the owner of the launch spot asked for privacy)

- [ ] Patch table and GeoJSON are the `--public` versions (coordinates rounded to two decimals), or are left out.
- [ ] No raw `flight.csv` from the real site is in the repository.
- [ ] Mission files (`*.waypoints`, `*.plan`) of the real site are left out, or replaced by the test field or synthetic versions. A mission file is a list of coordinates.
- [ ] SITL start locations, command history and notes with the site's coordinates are removed.
- [ ] Autopilot logs (`.bin`, `.tlog`) from the site are left out. They contain the whole track.
- [ ] Every published photo and video clip has had its GPS metadata removed and checked (`exiftool -gps:all FILE` prints nothing).
- [ ] No published image shows a recognizable shoreline, road, building or horizon that would locate the site. This includes the stitched map and screenshots of the ground station.
- [ ] The field report's site section matches the precision agreed.
- [ ] Searched the repository for latitude and longitude patterns, the site's name and the town's name.

## 3. Personal data

- [ ] No home address, phone number or personal email in any file. The test field or bench location is not your home coordinates.
- [ ] No scan or photo of the remote pilot certificate, registration paperwork or ID.
- [ ] Remote ID module serial number and aircraft registration number are not in published photos, logs or the flight log. (The registration number is marked on the aircraft. Check close-up photos.)
- [ ] `build-record/flight-log.csv` uses initials only, and site coordinates are blanked in the public copy if the site is private.
- [ ] Permission letters and emails are left out or have names, addresses and signatures removed.
- [ ] Photo metadata does not carry your name, phone model owner name or home location.
- [ ] Git commit author name and email are ones you are content to make public.

## 4. Secrets

- [ ] Searched for: password, passwd, ssid, key, token, secret.
- [ ] The Raspberry Pi's Wi-Fi configuration, SSH keys and any `.env` file are not in the repository.
- [ ] The autopilot parameter file has been read line by line for anything that identifies you, your network or the site.

## 5. What should be there

- [ ] Autopilot parameter file, with one line saying which firmware version it came from.
- [ ] Mission file for the test field or a synthetic site, and the script that generates missions.
- [ ] Payload logger code and the Module 6 scripts, with tests passing.
- [ ] Synthetic dataset generator, clearly labeled synthetic.
- [ ] Drawings, wire list, test cards, improvement study.
- [ ] Field report (public version), the patch table and the coverage report.
- [ ] Every source cited in the report is marked as read in `sources.md`.
- [ ] A license file, and a README that says what the project is, what it is not (not a product, not flight advice), and the wildlife limits it flew under.

## 6. History and the outside test

- [ ] `git log --all --stat` has been checked for any removed file that held coordinates, personal data or secrets. If one is found, publish from a fresh repository with clean history, not from this one.
- [ ] A second person, or an AI assistant given only the repository, was asked to find where it was flown and who flew it, and could not.
- [ ] After publishing: opened the public page in a private browser window and re-checked the patch table, map images and mission files.

## 7. Sending the data

After the checklist above has zero open lines. The list is MISSION.md "Who gets the data".

- [ ] Email sent to the Charles River Watershed Association's fieldwork staff, with the field report and the stitched map. The draft is at the end of `field-report.md`. Date:
- [ ] Each "sure" patch added to the association's invasive species iNaturalist project, or a date set to do it. Date:
- [ ] The map of their land sent to the owner of the launch spot or the town conservation commission, with thanks. Date:
- [ ] July water chestnut flight only: each patch sent through the state aquatic plant sighting report. Date, or "not flown":
- [ ] Nothing sent claims more than the report's Limits section allows.

A reply is not required. If nobody answers, the survey is still complete.

**Checked by:**        **Date:**        **Open lines:**
