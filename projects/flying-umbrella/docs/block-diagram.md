# Flying Umbrella — Block Diagram

Research-stage design. SVG copy: [`../assets/block-diagram.svg`](../assets/block-diagram.svg)

## Hardware blocks

```mermaid
flowchart TB
    subgraph Airframe["Airframe"]
        CAN[Canopy 90-110 cm<br/>waterproof, slow-descent shape]
        ARM[Folding arms + full prop cage]
        MOT[4x motors + propellers]
    end
    subgraph Power["Power"]
        BAT[3S/4S LiPo battery]
        PDB[Power distribution + BEC]
        BMS[Battery monitor]
    end
    subgraph Compute["Compute & sensing"]
        FC[Flight controller<br/>Pixhawk class: IMU, baro]
        PI[Companion computer<br/>Raspberry Pi class]
        TOF[ToF depth camera<br/>head tracking]
        GPS[GPS + compass]
        ENV[Wind / rain sensors]
    end
    subgraph Ground["Ground / user"]
        APP[User app<br/>start, land, status]
        TX[Operator radio<br/>override + kill switch]
        TAG[Optional follow tag<br/>patent FTO required]
    end
    BAT --> PDB --> MOT
    PDB --> FC
    PDB --> PI
    BMS --> FC
    BMS --> PI
    TOF --> PI
    ENV --> PI
    GPS --> FC
    PI -->|setpoints| FC
    FC -->|ESC signals| MOT
    MOT --> ARM --> CAN
    APP -.->|BLE/Wi-Fi| PI
    TX -.->|RC link| FC
    TAG -.->|tracking signal| PI
```

## Software blocks

```mermaid
flowchart LR
    A[Depth frame] --> B[Head/shoulder detection]
    B --> C[Tracking filter<br/>position + velocity estimate]
    C --> D[Follow controller<br/>centre above user, height hold]
    D --> E[Safety supervisor<br/>battery, wind, geofence, faults]
    E -->|approved setpoints| F[Flight controller]
    E -->|fault| G[Land-beside / emergency]
    H[Telemetry log] --- C
    H --- E
```

## Interfaces
- Companion ↔ flight controller: MAVLink-style setpoints, heartbeat failsafe.
- App ↔ companion: BLE/Wi-Fi, start/land/status only; no direct motor control.
- Operator radio: independent override + kill switch, highest priority.
- Logging: every flight logged (tracking quality, battery, wind, incidents)
  for safety review before any person-under-drone test.
