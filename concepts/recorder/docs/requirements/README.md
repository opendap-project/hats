# Recorder HAT requirements

Requirements for this project.

| ID | Requirement | Priority | Status |
|---|---|---|---|
| REC-001 | This HAT is a complete project: hardware, case, firmware, software, Blackbird OS package and its own tooling. | must | Confirmed |
| REC-002 | Its Blackbird OS software shall be a custom implementation built on popular open-source software for its domain, optimized for this HAT and the board. | must | Confirmed |
| REC-003 | It shall mount through the OpenDAP HAT Standard. | must | Confirmed |
| REC-004 | It may include on-board AI features. | should | Draft |
| REC-005 | The HAT shall be an audio recorder inspired by Tascam. | must | Confirmed |
| REC-006 | The HAT shall reach the device only through its USB port and meet the minimum conditions of [hat-standard interface v2](https://github.com/opendap-project/hats/blob/main/standard/docs/specs/interface-v2.md) (HCS-027 to HCS-031): standard USB classes, the identity capability, USB PD power rules, firmware recoverable over USB. | must | Draft |
| REC-007 | The HAT shall present audio as USB Audio Class 2 (asynchronous), with its own clock and its own monitoring output. | must | Draft |

## Context

- [RFC 0003](https://github.com/opendap-project/rfcs/blob/main/text/0003-blackbird-os.md): the HAT's software is a Blackbird OS package (REC-001, REC-002).
- [RFC 0014](https://github.com/opendap-project/rfcs/blob/main/text/0014-hat-interface-v2-usb-only.md): the HAT reaches the device only through its USB port (REC-006, REC-007).
- [RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md): the HAT is a concept of the hats repository, in `concepts/recorder/`, with no design work yet.
