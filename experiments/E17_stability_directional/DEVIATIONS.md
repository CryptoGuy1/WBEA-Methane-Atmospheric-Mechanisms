# E17 deviations and documented actions
- **D1 (seal-test exemption, before any analysis):** E17 reads the sealed 2026 panel, already opened by the registered confirmation, for support diagnostics. `tests/test_seal.py` gains a named exemption for `experiments/E17_stability_directional`, mirroring E13's. No other test or frozen file is changed.
