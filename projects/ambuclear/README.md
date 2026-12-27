# AmbuClear + Drone Doctor

**Ambulance gets a flat road. Victim gets a doctor before the ambulance.**

Open-source simulation and design research for two linked road-safety systems
for rural India:

- **Drone Doctor** — a crash trigger (112 / SOS / roadside camera / sensor,
  with GPS) launches a drone from a rooftop dock. It streams HD + thermal
  video to a doctor and the receiving hospital; the doctor guides a bystander
  by speaker in the local language, and the trauma team is pre-alerted before
  the ambulance arrives.
- **AmbuClear** — a retractable speed breaker: raised for normal traffic
  (~25 km/h), dropping completely flush in 3–5 seconds **only** for a
  verified ambulance, then auto-resetting. Solar + LoRa, designed to work
  offline.

## Status — honest

- Concept + runnable decision-logic simulation + pitch materials.
- Submitted to the **IIT Madras CoERS × PanIIT Road Safety Hackathon 2027**
  on 2026-12-24 (Theme 03 — Emergency Care that Saves Crash Victims, also
  supporting Theme 01). Shortlisting was scheduled for 2026-12-28.
  **This project has not won that or any other hackathon.**
- No hardware has been built or field-tested yet. Drone speed (~97 km/h),
  arrival times (~86 s near dock / ~3 min rural zone), breaker retract time
  (3–5 s) and battery turnaround (<90 s) are **design targets to validate in
  a pilot**, not measured results.
- Local AI is limited to translation, checklists and route summaries. Every
  medical decision is made by a human doctor.

## Why

In 2024, rural areas accounted for about 70.8% of India's road deaths,
over-speeding was linked to roughly 70% of crashes, and crash severity
reached about 36.3 deaths per 100 accidents (figures cited in the hackathon
submission). After a rural crash, no doctor reaches the victim during the
golden hour — and the speed breakers that slow traffic also delay and jolt
ambulances. AmbuClear + Drone Doctor attacks both halves of that problem.

## Run the simulation

No dependencies beyond Python 3.10+.

```bash
python3 -m ambuclear.simulation   # from src/, or:
PYTHONPATH=src python3 -m ambuclear.simulation
```

Scenarios covered: rural crash dispatch + ETA, verified ambulance retract,
unverified claim rejected, private-car anti-fake rejection, power-failure
fail-safe (breaker stays flat, warning light on).

## Run the tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Repository layout

```
src/ambuclear/     decision-logic simulation (dispatch, verification, fail-safe)
tests/             unit tests for the logic paths above
docs/              architecture and design notes
ROADMAP.md         what gets built/validated next, in order
CONTRIBUTING.md    how to help
SECURITY.md        how to report a safety/security issue
```

## Safety design rules

1. The breaker retracts only on an authenticated ambulance signal **plus**
   camera confirmation — never for a following private car.
2. On power failure the breaker fails **flat** with a warning light, so the
   ambulance route is never made more dangerous.
3. The drone never makes medical decisions; it is a camera, a speaker and a
   first-aid kit carrier for a human doctor.

## Maintainer

Primary maintainer: [@ai-haxker](https://github.com/ai-haxker).
This is a new, small project — issues, questions and pull requests are
welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).

## Live demo, video, presentation
- Live demo: https://demo-by-dox.vercel.app/
- Video: https://drive.google.com/file/d/1XZoZtYX10VPKMdOT298oIQoyb7Nqi8gP/view
- Presentation: https://docs.google.com/presentation/d/1_Qm3vZ3wfblVj_oxfrxv1rRDD7iXNVbr/edit?slide=id.p1
