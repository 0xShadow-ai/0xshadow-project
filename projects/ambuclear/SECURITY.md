# Security & Safety Policy

AmbuClear + Drone Doctor is safety-adjacent research: a wrong decision could,
in a future hardware version, affect ambulances, drones and road users.
Reports are taken seriously even at simulation stage.

## Reporting

- Preferred: open a private report via GitHub Security Advisories on this
  repository ("Security" tab → "Report a vulnerability"), if enabled.
- Otherwise open a GitHub issue titled `[security]` **without** exploit
  details, and the maintainer will arrange a private channel.

Please include: affected file/logic path, the unsafe state it can reach
(e.g. breaker retracts for an unverified vehicle, breaker stays raised on
power failure, drone dispatched without a valid trigger), and a minimal
reproduction using the simulation.

## Scope

In scope: decision logic in `src/ambuclear/` (verification, fail-safe,
dispatch), CI configuration, and design documents that state unsafe
behaviour as intended.

Out of scope: third-party services (112/108 systems, LoRa networks, drone
vendors), and any real-world deployment — none exists yet. Do not test
against real emergency infrastructure.

## Response

This is a small volunteer project. Expect an acknowledgement within about a
week; fixes land as normal commits with credit in the commit message unless
you ask otherwise.
