# OpenDAP HAT Standard

The OpenDAP HAT Standard: the interface between the T1 and its HATs, device side and accessory side. A HAT swaps the basic back cover for a HAT case; this standard defines that rear interface (mechanics, pinout, electrical, power and identification over USB), plus reference designs and a compliance kit for accessory developers.

## Working here

- The HAT interface v2 contact, power and pogo-field tables are edited in `interfaces/hat-v2/*.toml`; the spec's tables between `generated` markers are rendered with `python3 tools/hat_interface.py render` and checked in pre-commit. The schemas beside them are profiles of `opendap.interface/v1` (tools): they keep `allOf` with the base's `$ref` and `unevaluatedProperties: false`, and `interface.toml` lists them; `hat_interface.py` and the tests need the tools package `odw` the hooks pin. Values are copied from a cited source, never inferred.
- Requirements are edited in `docs/requirements/requirements.toml`; `docs/requirements/README.md` is rendered from it with `odw req render` and never edited by hand.
