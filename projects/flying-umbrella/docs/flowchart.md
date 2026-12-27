# Flying Umbrella — Flowcharts

Research-stage design. No hardware built yet. Diagrams render on GitHub (Mermaid).
SVG copies: [`../assets/flowchart.svg`](../assets/flowchart.svg)

## 1. User flow

```mermaid
flowchart TD
    A[User opens app / presses start] --> B{Pre-flight checks pass?<br/>battery, wind, GPS, cage, geofence}
    B -- No --> B1[Show reason, stay grounded]
    B -- Yes --> C[Operator arms drone, safety pilot ready]
    C --> D[Drone takes off to side of user, climbs to shade height ~2.2 m]
    D --> E[Depth camera locks user head/shoulders]
    E --> F[Follow mode: stay centred above user]
    F --> G{User stops / presses land?}
    G -- No --> F
    G -- Yes --> H[Move beside user, descend, land, disarm]
    H --> I[Session summary: time, battery, incidents]
```

## 2. System flow (control loop, ~20-50 Hz inner / 5-10 Hz tracking)

```mermaid
flowchart LR
    S1[ToF depth camera] --> P[Companion computer<br/>head tracking + follow logic]
    S2[IMU + barometer] --> FC[Flight controller<br/>stabilisation]
    S3[GPS + compass] --> FC
    S4[Wind / rain sensors] --> P
    P -->|position setpoints| FC
    FC --> M[ESCs + 4 motors]
    M --> D[Canopy drone moves]
    D --> S1
    R[Operator radio<br/>kill switch / override] --> FC
    B[Battery monitor] --> P
    B --> FC
```

## 3. Safety state machine

```mermaid
stateDiagram-v2
    [*] --> GROUNDED
    GROUNDED --> PREFLIGHT: start pressed
    PREFLIGHT --> GROUNDED: check fails
    PREFLIGHT --> TAKEOFF: checks pass + operator arm
    TAKEOFF --> FOLLOW: tracking locked
    FOLLOW --> FOLLOW: tracking ok, battery ok, wind ok
    FOLLOW --> HOLD: tracking lost < 3 s
    HOLD --> FOLLOW: tracking regained
    HOLD --> LAND_BESIDE: tracking lost >= 3 s
    FOLLOW --> LAND_BESIDE: low battery / high wind / sensor fault
    FOLLOW --> LAND_BESIDE: user or operator land command
    FOLLOW --> EMERGENCY: kill switch / motor fault
    EMERGENCY --> [*]: motors cut, canopy slow-descent, alert
    LAND_BESIDE --> GROUNDED: landed + disarmed
```

Safety rules: never land/drop onto the user; auto-land **beside** the user;
full prop cage; geofence + max height ~3 m; operator kill switch always live;
no person under the drone until cage + kill switch are proven on the bench.
