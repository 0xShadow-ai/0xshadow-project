# Flying Umbrella — Starting Research (27 Dec 2026)

Research only. No hardware built, nothing for sale, no design copied.
Prices are approximate India listings, Dec 2026; verify before buying.
Rules summary is not legal advice; check DGCA/eGCA before any flight.

## 1. What exists already

### I Build Stuff flying umbrella (the reel)
- Creator: I Build Stuff channel, Instagram @ibuildstuffyt; coverage names
  the maker inconsistently as John Xu or John Tse. Mechanical engineering
  background (MIT per Instagram bio).
- 2024 v1: remote-controlled drone umbrella. Jan 2026 v2 "Flying Umbrella
  2.0": autonomous follow-me.
- How v2 reportedly works: quadcopter hidden under a normal canopy, four
  motors on folding carbon-fiber-nylon / 3D-printed arms, time-of-flight
  (ToF) depth camera underneath finds the user's head, Raspberry Pi
  processes depth and commands a flight controller to stay centred above.
  GPS was tried and found too coarse for head-level positioning.
- Reported limits: ~10–15 min battery, struggles in stronger wind, noise,
  exposed propellers near head, no retail product/price/launch plan.
  Handles moderate gusts and steady/heavy rain in demos; not a certified
  weatherproof consumer drone.

### Patents / prior art (do not copy claims)
- US20220087377A1 / US11737529B2 "Flying Umbrella Assembly" (Yasiel Garcia,
  filed 2020, granted 2023): drone + removable umbrella + user-carried
  tracking unit broadcasting a signal; phone sun-tracking data. Active US
  patent — a tracking-tag design may read on these claims in the US.
- WO2018/228461: UAV holding an umbrella for a vehicle occupant getting
  in/out, vehicle-carried.
- EP2939922A1 (2015): transformable frisbee-umbrella UAV with foldable flaps.
- CN111788118A "Paradrone": umbrella/parafoil structure + drive unit,
  parachute-like slow landing on power loss.
- 11+ backpack-umbrella patents also exist (non-flying hands-free shade).
- Action before selling anything: freedom-to-operate search (India + US),
  especially tracking-unit claims; design around, license, or stay research.

### Competitors / substitutes
- No mass-market flying umbrella found for sale. Category is prototypes.
- Substitutes people actually buy: normal umbrella (₹300–1,500), raincoat,
  backpack/hands-free umbrella, golf umbrella + caddie, shade sails/tents.
- Adjacent tech: follow-me camera drones (DJI etc.) — prove tracking works,
  but they are not shade and are not meant to hover at head height in rain.

## 2. Market niches (ranked)
1. **Events / film / VIP shade** — rental/service model, trained operator,
   controlled area. Best first revenue: sell the service, not the drone.
2. **Golf** — hands free between shots, open ground, paying users.
3. **Construction / outdoor work shade** — sun heat in India; needs long
   endurance or tethered power, safety case is hard.
4. **Accessibility** — wheelchair users who cannot hold an umbrella.
   Real need, highest safety bar.
5. **Consumer rain umbrella** — biggest dream, worst economics: charge,
   carry, noise, 15-min battery vs a ₹500 umbrella. Last, not first.

## 3. Components / BOM (India, approx.)
Prototype target: micro category, <2 kg all-up, canopy ~90–110 cm.

| Part | Example | Approx. ₹ |
|---|---|---|
| Flight controller | Pixhawk 2.4.8 class | 7,500–11,600 |
| Frame + arms | F450-class / custom carbon + 3D print | 700–6,000 |
| Motors ×4 | A2212 1000KV class | 1,600–4,800 |
| ESCs ×4 | 30A SimonK/BLHeli | 1,700–3,000 |
| Propellers + guards/cage | 1045 pairs + safety cage (custom) | 500–3,000 |
| Battery | 3S/4S LiPo 2200–5200 mAh ×2 | 3,500–11,000 |
| Charger | Balance charger | 400–8,000 |
| Radio TX/RX (safety override) | FlySky FS-i6X class | 6,200–6,600 |
| Companion computer | Raspberry Pi 5 (4/8GB; prices volatile) | 6,400–22,000 |
| Depth camera | Arducam ToF for Raspberry Pi | ~7,000 |
| GPS + compass | NEO-7M/M10 class | 1,400–2,500 |
| Canopy + waterproofing | Umbrella canopy, conformal coat, seals | 1,000–4,000 |
| Misc | Wiring, XT60, straps, spares, tools | 2,000–5,000 |

- **Lean indoor prototype: ~₹35,000–55,000.** Weatherproof follow-me
  version with spares: **~₹60,000–1,20,000.** A sellable certified product
  would cost far more (type certification, insurance, support).
- Reference point: a complete Pixhawk F450 GPS quad parts list in India is
  ~₹20,900–28,400 before companion computer, depth camera, canopy, cage.

## 4. India drone rules (DGCA, Drone Rules 2021 as amended)
- Categories by all-up weight: Nano ≤250 g, Micro >250 g–2 kg,
  Small >2–25 kg. A flying umbrella will be **Micro** (maybe Small).
- Micro: registration/UIN required, type certificate required to operate,
  third-party insurance required, Remote Pilot Certificate required for
  commercial use. Nano exemptions do not apply at this weight.
- Registration moved Digital Sky → DGCA eGCA; registration of
  non-type-certified drones was reported suspended (Nov 2025 notice) —
  verify current status before building for public flight. Model/research
  exemptions are narrow; a recognised startup/institution testing on its
  own ground in a green zone has some relief — confirm in writing.
- Airspace: green zone up to 400 ft without permission; yellow/red need
  prior permission. Never endanger people/property; visual line of sight;
  no BVLOS. Flying at head height over/near people in public is exactly
  what the rules and liability make hard — controlled/private areas and
  trained operator first.
- Penalties can reach ₹1 lakh for paperwork offences; endangering people
  is far more serious. Get insurance and legal advice before demos.

## 5. Safety design rules (non-negotiable)
- Full prop guards / cage; no exposed rotor near head height.
- Kill switch + manual override radio always; geofence + max height ~3 m.
- Auto-land on low battery, tracking loss, wind limit, or sensor fault —
  land *beside* the user, never drop onto them. Parachute/slow-descent
  canopy behaviour on power loss (see Paradrone prior art).
- Waterproofing + thermal: sealed electronics overheat; vent/heat-sink
  design, conformal coating, rain testing on bench before flight.
- Noise budget, downwash (rain blown sideways under canopy), and
  bystander exclusion zone in every test.

## 6. Differentiation with AmbuClear
- Shared stack: autonomous follow, depth/vision tracking, obstacle
  awareness, offline-first control, human-in-the-loop safety gates,
  LoRa status link, simulation-first testing.
- AmbuClear = emergency response (doctor-guided drone + smart breaker);
  Flying Umbrella = personal shade. Same engineering, different buyer.
- Wedge: **service-first shade drone for events/film/golf in India** with
  trained operator + safety cage + Hindi/regional voice control, instead
  of copying a consumer rain gadget.

## 7. 90-day MVP plan
- **Days 1–30:** Simulation + bench rig. Tracking algorithm on recorded
  depth data, canopy aerodynamics/downwash test with a fan, BOM freeze,
  patent FTO first pass, talk to 10 event/golf users.
- **Days 31–60:** Indoor scale prototype (caged props, follow-me tag,
  auto-land). No person under it until cage + kill switch proven.
  Wind/rain bench tests.
- **Days 61–90:** Controlled outdoor demo on private ground, green zone,
  operator + safety pilot, insurance/legal check, demo video, waitlist /
  LOI from 2 event or golf partners. Decide: service pilot or stop.

## 8. Risks
- Regulation/liability for flight over people (highest).
- Battery 10–15 min vs user expectation; wind and downwash in real rain.
- Patent FTO (US tracking-unit patent; others above).
- Unit economics vs ₹500 umbrella; support/repair burden.
- Noise and social acceptance in crowds.
- Copying the viral design instead of building a defensible niche product.

## Sources
- Popular Science, I Build Stuff flying umbrella:
  https://www.popsci.com/diy/drone-umbrella/
- Gadget Review, John Tse build details:
  https://www.gadgetreview.com/canadian-engineer-builds-a-drone-powered-umbrella-that-follows-you-in-the-rain-it-actually-keeps-you-dry
- iTechGuides, prototype status + name inconsistency:
  https://www.itechguides.com/hands-free-flying-umbrella-follows-you-in-the-rain-but-its-still-a-prototype/
- US20220087377A1 Flying Umbrella Assembly:
  https://patents.Google.Com/patent/US20220087377A1/en
- WO2018/228461 UAV holding umbrella:
  http://patentscope.wipo.int/search/en/WO2018228461
- DGCA rules guides (verify on eGCA):
  https://goxone.com/blog/dgca-drone-rules-india
  https://mark400.com/guides/drone-rules
- India parts pricing:
  https://findmychips.com/project/self-flying-drone
  https://fioparts.com/products/arducam-time-of-flight-camera-for-raspberry-pi
