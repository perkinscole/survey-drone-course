# Where these thrust curves came from

Four files in the RASP `.eng` text format, copied on 2026-12-08 from the public repository [openrocket/motor-database](https://github.com/openrocket/motor-database), folder `data/thrustcurve.org/Estes Industries/`. That repository's README says its data is downloaded from John Coker's [ThrustCurve.org](https://www.thrustcurve.org/).

| File here | File there | What its own comment lines say |
| --- | --- | --- |
| `Estes_A8.eng` | `A8_5f4294d20002e900000004e3.eng` | "Estes A8 RASP.ENG file made from NAR published data", produced October 3, 2000 |
| `Estes_B6.eng` | `B6_5f4294d20002e90000000414.eng` | "Estes B6-0 from NAR data by Mark Koelsch" |
| `Estes_C6.eng` | `C6_5f4294d20002e900000004e7.eng` | "Estes C6 RASP.ENG file made from NAR published data", produced October 3, 2000 |
| `Estes_D12.eng` | `D12_5f4294d20002e900000004ea.eng` | "Estes D12 RASP.ENG file made from NAR published data", produced October 3, 2000 |

The only change made: Windows line endings were converted to Unix line endings.

## Read these before you rely on a number

- **Each curve is an average of test firings.** Your motor will differ. Build Session B has you move the impulse by 10% to see what that does.
- **The masses in the header are not your motor's mass.** The B6 file describes the B6-0 booster version, which has no delay and no ejection charge, so a B6-4 weighs more. Weigh every motor and pass `--motor-mass-g`.
- **The delays in the header are what the file's author listed**, not a statement of what is sold today. Read the delays off the package.
- The repository holds more than one file for some motors, and they differ slightly. These were chosen because their comments name NAR published data as the source.
- **The D12 file is not a motor this module flies.** It is a 24 mm motor. It is here so the capstone can show that ten of them hold about 211 g of propellant (21.1 g each by this file), which is over the 125 g model rocket limit.
- **Propellant mass differs between sources, and it matters for the capstone.** `Estes_C6.eng` says 10.8 g. A second C6 file in the same repository, `C6_5f4294d20002e90000000833.eng`, says 12.48 g. A search summary of a maker's page gave 12.2 g. For the B6, this file says 5.6 g and a search summary of a handout gave 6.24 g. **For any sum against the 125 g limit, read the propellant mass printed by the maker for the motors you will fly.** `tools/cluster_report.py --propellant-g` takes it.
- ThrustCurve.org and nar.org could not be opened from the network this module was written on. The files were read on GitHub only.

## Header line

```
name  diameter_mm  length_mm  delays  propellant_mass_kg  total_mass_kg  maker
```

Then one `time_s thrust_N` pair per line, ending at zero thrust.
