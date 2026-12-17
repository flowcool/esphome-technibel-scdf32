# SCDF32C5I powered-off inspection

Use this checklist for [V2 phases 11 and 12](plan-v2-validation.md#phase-11--ac-unit-inspection-power-off).
Phase 10 must pass first. Inspect only the indoor unit. Keep the Piste A
transmitter available as the fallback.

## Before opening the unit

- [ ] Record the model and product code from the unit label. Use them to find
  the applicable service manual and wiring diagram. Start with the
  [Technibel technical library](https://www.technibel.com/librairie-technique.html).
  Record the document number, revision and page. The project has no verified
  service manual for this unit.
- [ ] Have a person competent in electrical safe isolation identify and secure
  all supplies against reconnection, including any feed from the outdoor
  unit. Follow the applicable safe-isolation procedure. Before work starts
  near conductors, have that person verify absence of voltage at the work
  location and confirm that stored energy is safe. Use the specified discharge
  time. A wait alone does not establish a safe condition. If safe access cannot
  be established, leave the unit closed and stop. See
  [HSE HSR25, paragraphs 182–184 and 193–196](https://www.hse.gov.uk/pubns/priced/hsr25.pdf)
  for the distinction between switching off, isolation and stored energy.

## Phase 11 — Visual inspection

- [ ] Photograph the label, covers, connectors and cable routing before moving
  anything. Record the main board and receiver board identifiers and revisions.
- [ ] Photograph the receiver marking and pin orientation. Obtain the
  manufacturer's datasheet for the exact part, including its suffix. Record
  the document reference, the pin numbers for VCC, GND and signal, and the
  orientation of the datasheet drawing. Trace the visible signal path toward
  the controller. If the part is unreadable, keep the photo and stop the gate.
- [ ] Record the marked rails and connector pins. For each value, cite the
  board label or the applicable schematic. Mark any unknown value. Do not
  connect instruments to the PCB for this inspection.
- [ ] Photograph the power supply and both PCB faces where safe access
  permits. Mark the possible boundary between mains and logic on the photos.
  Leave inaccessible traces or components marked unknown.

## Phase 12 — Isolation evidence

- [ ] Mark every path across the boundary. Include the transformer,
  optocouplers, capacitors, connectors and cables, shields, and conductive
  mounting parts if present. For each path, record the board reference, exact
  part or connection, photo and source page.
- [ ] Use the matching service schematic or exact component documentation
  and traced board connections to show that the receiver GND belongs to an
  isolated secondary. A slot, transformer or controller marking alone is
  insufficient. If a path or the topology remains unknown, stop before the
  resistance check.
- [ ] Have the competent person recheck the safe condition before using
  resistance mode. Use only the identified logic GND and the appliance
  terminal block. Record the meter, range and stable reading for each pair.
  Include the range when the meter displays OL. Do not probe inside the
  primary supply. The checklist includes no energized measurements.

| Pair | Record | Acceptance |
|---|---|---|
| Logic GND to L (line) | Points, reading, range | Stable and greater than 1 MΩ |
| Logic GND to N (neutral) | Points, reading, range | Stable and greater than 1 MΩ |
| Logic GND to PE (protective earth) | Points, reading, range | Trace and explain any low-resistance bond |

Use these readings to support the topology evidence. A standard multimeter
cannot certify insulation strength. Stop if readings are unstable, L or N
reads 1 MΩ or less, or a low-resistance PE path remains unexplained.

## Record the result and restore the unit

- [ ] Record the date, unit and PCB identifiers, photo references, source
  pages, pin map, rails, boundary paths and resistance readings. Mark each
  phase as passed or blocked. For a blocked phase, name the missing evidence.
  Link the record from `infra-8xg.7`.
- [ ] Restore covers, connectors and cable routing from the initial photos.
  Have the competent person check restoration before returning the unit to
  service. If restoration is uncertain, leave the unit isolated.
- [ ] Keep B1 blocked until both phase gates pass. Keep the PC, USB analyzer,
  bench oscilloscope, XIAO common ground and BC337 interface disconnected
  throughout this inspection. Use Piste A if isolation remains uncertain.
