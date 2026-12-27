# Architecture (design)

Status: design research. Nothing below is built or field-tested; numbers
are design targets for a future pilot.

## System flow

```
Crash trigger                    Verified ambulance approach
112 / SOS / camera / sensor      authenticated signal + camera confirm
        | GPS                              | 150-500 m upstream
        v                                  v
Rooftop drone dock launch        Roadside pole (edge AI + LoRa)
        |                                  | LoRa, offline-capable
        v                                  v
Drone: HD/thermal/zoom video     Breaker retracts flush (3-5 s target)
Doctor guides bystander          Ambulance passes, zero jolt
Hospital pre-alert               Breaker auto-resets (~25 km/h traffic)
Traffic-police route alert
```

## Components (design targets)

| Component | Design |
|---|---|
| Drone dock | Weatherproof rooftop dock, automated launch, battery swap/charge <90 s target |
| Drone | ~97 km/h target, HD + thermal + zoom camera, speaker, first-aid kit |
| Roadside pole | Edge-AI camera, LoRa receiver, warning LEDs, solar + battery |
| Breaker | Recessed chamber, motor/lift, steel-rubber hump, drainage; raised ~25 km/h, flush in 3–5 s |
| Comms | LoRa for breaker signalling (offline), cellular where available for video |

## Decision logic (simulated in this repo)

- **Dispatch:** valid trigger + GPS → launch, ETA from dock distance,
  hospital pre-alert, route alert. Local AI: translation/checklist/route
  summary only; medical decisions stay with the human doctor.
- **Verification (anti-fake):** retract requires authenticated ambulance
  signal **and** camera confirmation. Either alone is rejected; a private
  car tailgating an ambulance never gets a flat road.
- **Fail-safe:** power failure → breaker flat + warning light. The system
  must never make the ambulance route more dangerous than no system.

## Known failure areas to test in a pilot

Night/rain camera detection, monsoon waterlogging of the chamber, drone
legality/BVLOS approval in India, connectivity loss, false triggers,
cost per site, maintenance in rural conditions.
