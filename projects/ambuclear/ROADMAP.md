# Roadmap

Current stage: concept + decision-logic simulation. Submitted to the IIT
Madras CoERS × PanIIT Road Safety Hackathon 2027 on 2026-12-24;
shortlisting scheduled 2026-12-28. No hardware built yet, no awards claimed.

## Phase 0 — simulation hardening (now)

- [x] Decision-logic simulation: dispatch, verification, anti-fake, fail-safe
- [x] Unit tests + CI
- [ ] More scenarios: sensor false positive, duplicate trigger, LoRa packet
      loss, breaker reset interrupted by a second ambulance
- [ ] Config file for design targets (speeds, distances, timings) instead of
      constants

## Phase 1 — design validation (desk research)

- [ ] Drone legality in India: BVLOS approval path, NPNT, airspace near
      hospitals/highways
- [ ] LoRa link budget for 150–500 m detection-to-breaker signalling, offline
      behaviour
- [ ] Solar + battery sizing for the roadside pole and breaker chamber
- [ ] Chamber engineering: monsoon waterlogging, drainage, load rating
- [ ] Cost-per-site estimate with sourced component prices

## Phase 2 — bench prototype (needs funding/partner)

- [ ] Tabletop breaker model: retract timing, fail-flat on power cut
- [ ] Authenticated ambulance signal prototype (signed beacon) + camera
      confirmation demo
- [ ] Drone dock mock-up and launch-latency measurement

## Phase 3 — pilot (needs institutional partner + approvals)

- [ ] Single-site pilot with a hospital / highway authority partner
- [ ] Measure: detection accuracy (day/night/rain), retract reliability,
      ambulance time saved, false-retract rate
- [ ] Publish pilot results, including failures

## Startup/research direction

Longer term this is hardware-AI startup research: edge-AI roadside sensing,
offline-first emergency signalling, and doctor-in-the-loop drone response
for rural roads. The open-source simulation and design notes come first;
any commercial step will be announced here, not assumed.
