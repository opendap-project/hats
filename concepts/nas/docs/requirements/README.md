# NAS HAT requirements

Requirements for this project.

| ID | Requirement | Priority | Status |
|---|---|---|---|
| NAS-001 | This HAT is a complete project: hardware, case, firmware, software, Blackbird OS package and its own tooling. | must | Confirmed |
| NAS-002 | Its Blackbird OS software shall be a custom implementation built on popular open-source software for its domain, optimized for this HAT and the board. | must | Confirmed |
| NAS-003 | It shall mount through the OpenDAP HAT Standard. | must | Confirmed |
| NAS-004 | It may include on-board AI features. | should | Draft |
| NAS-005 | The HAT shall provide SSD storage. | must | Confirmed |
| NAS-006 | The HAT shall provide Ethernet ports. | must | Confirmed |
| NAS-007 | The HAT shall reach the device only through its USB port and meet the minimum conditions of [hat-standard interface v2](https://github.com/opendap-project/hats/blob/main/standard/docs/specs/interface-v2.md) (HCS-027 to HCS-031): standard USB classes, the identity capability, USB PD power rules, firmware recoverable over USB. | must | Draft |
| NAS-008 | The HAT shall present its SSD as USB mass storage (UAS) and its Ethernet ports as USB network functions, behind a USB 3 hub. | must | Draft |

## Context

- [RFC 0003](https://github.com/opendap-project/rfcs/blob/main/text/0003-blackbird-os.md): the HAT's software is a Blackbird OS package (NAS-001, NAS-002).
- [RFC 0014](https://github.com/opendap-project/rfcs/blob/main/text/0014-hat-interface-v2-usb-only.md): the HAT reaches the device only through its USB port (NAS-007, NAS-008).
- [RFC 0017](https://github.com/opendap-project/rfcs/blob/main/text/0017-naming-and-topology.md): the HAT is a concept of the hats repository, in `concepts/nas/`, with no design work yet.
