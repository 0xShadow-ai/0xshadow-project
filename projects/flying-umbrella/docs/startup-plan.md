# Flying Umbrella — Startup Plan (starting research)

Honest status: research only, no prototype, no users, no sales.
Full research: [`../RESEARCH.md`](../RESEARCH.md) ·
Flowcharts: [`flowchart.md`](flowchart.md) ·
Block diagram: [`block-diagram.md`](block-diagram.md)

## Problem
Hands-free shade in rain/sun. A normal umbrella occupies a hand, fails in
wind, and does not help golfers, film crews, event guests, outdoor workers,
or wheelchair users. Viral demos (I Build Stuff flying umbrella, ~185k
likes on the reel) prove desire, not a business.

## Wedge / niche (service first, not consumer gadget)
1. **Events / film / VIP shade service** — trained operator, controlled
   area, rental per event. Best first revenue.
2. **Golf** — open ground, paying users, hands free between shots.
3. Construction/outdoor-work shade — needs endurance/tether, hard safety case.
4. Accessibility — real need, highest safety bar.
5. Consumer rain umbrella — last: 10-15 min battery + noise + carry burden
   vs a ₹500 umbrella.

## Product (MVP)
Caged quadcopter under a 90-110 cm canopy, ToF depth head-tracking,
companion computer + Pixhawk-class flight controller, operator kill switch,
auto land-beside on fault/low battery/wind. Micro category (<2 kg target).

## BOM (India, approx. Dec 2026)
- Lean indoor prototype: **₹35,000-55,000**
- Weatherproof follow-me with spares: **₹60,000-1,20,000**
- Sellable certified product: far more (type certification, insurance, support).
Detail table in RESEARCH.md.

## Pricing / service model (hypothesis, validate)
- Event shade service: ₹15,000-50,000 per event day (operator + 2 units +
  spares), vs tents/umbrellas — must prove wow + reliability.
- Golf pilot: per-round rental at partner clubs, revenue share.
- No consumer sale until safety, battery, regulation, and FTO are solved.

## 90-day plan
- **Days 1-30:** simulation + bench rig, tracking on recorded depth data,
  canopy downwash fan test, BOM freeze, patent FTO first pass, 10 user talks.
- **Days 31-60:** indoor caged prototype, follow-me, auto-land; nobody under
  it until cage + kill switch proven; wind/rain bench tests.
- **Days 61-90:** controlled private-ground outdoor demo, green zone,
  operator + safety pilot, insurance/legal check, demo video, 2 partner
  LOIs (events/golf). Decide: service pilot or stop.

## Risks
- Regulation/liability: flight at head height over/near people (highest).
- Battery 10-15 min, wind, downwash blowing rain sideways, noise.
- Patent FTO: US11737529B2 tracking-unit claims + others; search before selling.
- Unit economics vs ₹500 umbrella; support/repair burden; social acceptance.

## India DGCA (summary, not legal advice)
Micro (>250 g-2 kg): UIN/registration, type certificate, third-party
insurance, Remote Pilot Certificate for commercial use. Green zone to
400 ft; VLOS; never endanger people. Verify current eGCA status before
any public flight; controlled/private areas + trained operator first.

## Differentiation
Same stack as AmbuClear Drone Doctor (autonomous follow, depth tracking,
offline-first, human-in-the-loop safety, simulation-first). Wedge is an
India service-first shade drone for events/film/golf with safety cage and
regional-language voice control — not a copy of the viral consumer gadget.

## Maintainer
Primary maintainer: @testingxbug-ai
