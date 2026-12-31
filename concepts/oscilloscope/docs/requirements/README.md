# Oscilloscope HAT requirements

Requirements for this project.

| ID | Requirement | Priority | Status |
|---|---|---|---|
| OSC-001 | This HAT is a complete project: hardware, case, firmware, software, Blackbird OS package and its own tooling. | must | Confirmed |
| OSC-002 | Its Blackbird OS software shall be a custom implementation built on popular open-source software for its domain, optimized for this HAT and the board. | must | Confirmed |
| OSC-003 | It shall mount through the OpenDAP HAT Standard. | must | Confirmed |
| OSC-004 | It may include on-board AI features. | should | Draft |
| OSC-005 | The HAT shall be an oscilloscope based on the DS212. | must | Confirmed |
| OSC-006 | The HAT shall reach the device only through its USB port and meet the minimum conditions of [hat-standard interface v2](https://github.com/opendap-project/hats/blob/main/standard/docs/specs/interface-v2.md) (HCS-027 to HCS-031): standard USB classes, the identity capability, USB PD power rules, firmware recoverable over USB. | must | Draft |
| OSC-007 | The HAT shall stream samples over High-Speed USB from its own MCU or FPGA. | must | Draft |

## Context

- [RFC 0003](https://github.com/opendap-project/rfcs/blob/main/text/0003-blackbird-os.md): the HAT's software is a Blackbird OS package (OSC-001, OSC-002).
- [RFC 0014](https://github.com/opendap-project/rfcs/blob/main/text/0014-hat-interface-v2-usb-only.md): the HAT reaches the device only through its USB port (OSC-006, OSC-007).
- [RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md): the HAT is a concept of the hats repository, in `concepts/oscilloscope/`, with no design work yet.
