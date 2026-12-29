# Changelog

## Unreleased

- Fixed: a sprinkler, link or detector device created in the editor no longer gets `QUANTITY='TEMPERATURE'`, which overrode its property set.

## 0.3.3

- Many more FDS keywords can be edited and survive opening and saving an input file, and 155 output quantities were added.
- Dialogs fit smaller screens: editor tabs and long forms scroll.
- Circular VENT input is written in the form FDS 6.10.1 accepts.
- Fixed: `TIME_AVERAGED=.FALSE.` on devices is no longer dropped when an input file is saved.
- Relative CSV paths in saved results visualizations now load.
- Repository links point to github.com/firetwinspyfds/FireTwins.

## 0.3.2 and earlier

Fixes from the December 2026 code review (finding ids in the regression tests `tests/unit/test_review_fixes_2026_12.py`):

- FDS writer: embedded quotes are doubled; `READ_BINARY`, `VALUE(1)`/`VALUE(2)` of `&ISOF` and an odd `GVEC` now round-trip.
- Tenability: visibility uses the FDS soot extinction coefficient (8.7 m2/g); FED, layer-height and HRR-curve edge cases corrected.
- Engineering: spill-plume, filling-time, sprinkler RTI and critical-velocity corrections.
- HVAC network solver: node-pressure Newton solution with mass conservation at every node.
- Runner: watchdog for silent runs, cancel/timeout status, one run at a time; shell quoting in cluster scripts.
- Security: the overlay-patch system (`.pyfdspatch`) was removed; add-ons in the add-ons folder run only after you approve them.
- Project files are saved atomically.
- Performance: the 3D view redraws only the objects that changed, the project tree rebuilds only when a row changes, and a burst of commands in one event-loop turn is coalesced into a few refreshes.
