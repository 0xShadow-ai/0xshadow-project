#!/usr/bin/env python3
"""
AmbuClear + Drone Doctor - decision-logic simulation (PoC)

This is an honest software simulation of the *decision logic*, not a claim
that the drone or the retractable breaker hardware has been built or tested.
It models, with the design targets stated in the pitch materials:

1. Crash trigger  -> Drone Doctor dispatch + ETA from a rooftop dock
2. Ambulance verification (anti-fake) -> breaker retracts only for a
   verified ambulance signal plus camera confirmation, never for a
   following private car
3. Fail-safe: on power failure the breaker stays FLAT with a warning light,
   so the ambulance route never becomes more dangerous
4. Route alert to traffic police + hospital pre-alert
5. Local-AI boundary: translation / checklist / route summary only;
   every medical decision is made by the human doctor

Run:  PYTHONPATH=src python3 -m ambuclear.simulation
"""
from dataclasses import dataclass

DRONE_SPEED_KMH = 97.0          # design target, to validate in pilot
BREAKER_RETRACT_SEC = 4.0       # design target: 3-5 s
NORMAL_TRAFFIC_KMH = 25.0       # raised breaker holds traffic near this
DETECTION_DISTANCE_M = 500.0    # upstream detection point


@dataclass
class Event:
    kind: str            # "crash" | "ambulance" | "private_car" | "power_failure"
    distance_km: float = 0.0        # crash distance from drone dock
    verified_signal: bool = False   # authenticated ambulance signal
    camera_confirms: bool = False   # edge-AI sees beacons / ambulance shape


def drone_eta_seconds(distance_km: float) -> float:
    if distance_km < 0:
        raise ValueError("distance_km must be non-negative")
    return distance_km / DRONE_SPEED_KMH * 3600


def breaker_should_retract(event: Event) -> bool:
    """Retract only for a verified ambulance: signal AND camera."""
    return (
        event.kind == "ambulance"
        and event.verified_signal
        and event.camera_confirms
    )


def handle(event: Event) -> list[str]:
    log = []
    if event.kind == "crash":
        eta = drone_eta_seconds(event.distance_km)
        log.append("112/SOS/camera trigger received with GPS location")
        log.append(f"Drone Doctor launches from rooftop dock, ETA {eta:.0f} s "
                   f"for {event.distance_km:.1f} km (design target)")
        log.append("Live HD/thermal video to doctor + hospital pre-alert sent")
        log.append("Doctor guides bystander by speaker; local AI only "
                   "translates and prepares the checklist")
        log.append("Route alert sent to traffic police: clear the junctions")
    elif event.kind == "ambulance":
        if breaker_should_retract(event):
            log.append(f"Verified ambulance detected {DETECTION_DISTANCE_M:.0f} m ahead")
            log.append(f"Warning LEDs amber; breaker retracts flat in "
                       f"{BREAKER_RETRACT_SEC:.0f} s")
            log.append("Ambulance passes with zero jolt; breaker auto-resets "
                       f"for normal traffic (~{NORMAL_TRAFFIC_KMH:.0f} km/h)")
        else:
            log.append("Ambulance claim NOT verified - breaker stays raised")
    elif event.kind == "private_car":
        log.append("Private car (even following an ambulance): no verified "
                   "signal, breaker stays raised - anti-fake check holds")
    elif event.kind == "power_failure":
        log.append("Power failure: breaker FAIL-SAFE stays FLAT, warning "
                   "light on - ambulance route is never made more dangerous")
    else:
        log.append(f"Unknown event ignored: {event.kind}")
    return log


SCENARIOS = [
    ("Rural crash 4.5 km from dock", Event("crash", distance_km=4.5)),
    ("Verified ambulance", Event("ambulance", verified_signal=True,
                                 camera_confirms=True)),
    ("Unverified ambulance claim", Event("ambulance", verified_signal=False,
                                         camera_confirms=True)),
    ("Signal without camera confirmation",
     Event("ambulance", verified_signal=True, camera_confirms=False)),
    ("Private car tailgating", Event("private_car")),
    ("Power failure at the breaker", Event("power_failure")),
]


def main() -> None:
    for title, event in SCENARIOS:
        print(f"\n== {title} ==")
        for line in handle(event):
            print(f"  - {line}")
    print("\nAll design targets above are to be validated in a pilot; "
          "no hardware results are claimed.")


if __name__ == "__main__":
    main()
