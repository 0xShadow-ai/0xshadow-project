# Contributing

Thanks for looking. This is a small, new project maintained by
[@ai-haxker](https://github.com/ai-haxker); contributions of any size help.

## Good first contributions

- Simulation scenarios: night/rain detection failure, connectivity loss,
  duplicate triggers, ambulance arriving while the breaker is resetting.
- Tests for edge cases in verification and fail-safe logic.
- Docs: clearer architecture diagrams, translations of bystander guidance
  checklists, cost-per-site research with sources.
- Hardware research notes (LoRa range, solar sizing, chamber drainage) —
  cite sources, mark estimates as estimates.

## Ground rules

1. **Honest claims.** Design targets stay labelled as design targets until
   measured. No invented results, users, awards or deployments.
2. **Safety first.** Changes must preserve: retract only for a verified
   ambulance (signal + camera), fail flat on power failure, human doctor
   makes all medical decisions.
3. **No real emergency infrastructure.** Never test against live 112/108
   systems or real ambulances.

## Workflow

1. Fork, branch, make the change.
2. Run the tests: `PYTHONPATH=src python3 -m unittest discover -s tests -v`
3. Open a pull request explaining what changed and why. Link the issue if
   there is one.

Python 3.10+, standard library only for now — please discuss before adding
a dependency.
