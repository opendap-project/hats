# HATs

The OpenDAP HAT Standard and the OpenDAP HATs, in one repository:

| Folder | Content |
| --- | --- |
| [`standard/`](standard/README.md) | The OpenDAP HAT Standard: the interface between the T1 and its HATs (mechanics, pinout, electrical, power, identification over USB), reference designs and a compliance kit |
| [`radio/`](radio/README.md) | Radio HAT: software-defined radio based on HackRF Pro |
| [`camera/`](camera/README.md) | Camera HAT: action camera |
| [`outdoor/`](outdoor/README.md) | Outdoor HAT: satellite messaging with SOS, multi-band GNSS, LoRa mesh and its own battery |
| [`concepts/`](concepts/) | HATs without design work yet: their requirements and concept art (HUB, NAS, oscilloscope, powerbank, recorder, VNA, Wired) |

A concept becomes a folder of its own when its design starts. A new HAT starts from the HAT template in the [OpenDAP Developer Kit](https://github.com/opendap-project/devkit/tree/main/templates/hat). Each folder keeps its own `docs/`; the licence texts are in `LICENSES/`. The folders came from the former `hat-standard` and `hat-<name>` repositories with their history ([RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md)).

## Tests

Tests never inherit a hook's `GIT_*` variables: under pre-commit, git exports `GIT_DIR`, `GIT_INDEX_FILE` and others, and a test whose git inherits them acts on the repository being committed. `standard/tests/conftest.py` removes them before every test (an autouse fixture). Each language's protection is in the Developer Toolkit's [rule](https://github.com/opendap-project/tools#tests-never-inherit-a-hooks-git-variables); `odw audit` flags a test file that runs git without it.

## License

This repository follows the [REUSE](https://reuse.software) layout: licence texts in `LICENSES/`, and the root `REUSE.toml` maps every path. Copyright © 2026 The OpenDAP Project.
