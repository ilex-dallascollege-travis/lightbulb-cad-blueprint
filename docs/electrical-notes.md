# Electrical Notes — How the Bulb Works and Why It Matters to the Drawing

These are study notes for the electrical side of Phase 1. They explain the
parts drawn in the blueprint. They are not a wiring instruction for mains
voltage.

## 1. The circuit through one lamp

The lamp is a simple series circuit with one resistive load:

```
socket contact  →  bottom contact (item 6)  →  lead wire  →  support wire
     →  coiled filament (item 2)  →  support wire  →  lead wire
     →  screw base shell (item 5)  →  socket shell
```

- The **screw base shell** is one terminal.
- The **bottom contact** is the other terminal.
- The two terminals must never touch each other inside the lamp; the glass stem
  and the base insulator keep them apart.

## 2. Which side is which in a socket

In the usual North American lamp holder (E26):

- The **screw shell** connects to **neutral** (white).
- The **bottom contact** connects to the **hot** conductor (black), through the
  switch.

The reason is safety: the screw shell is the part a person can touch while
screwing the lamp in. It should be at neutral potential so a touch does not
complete a circuit to ground.

This is why the drawing puts the **contact dome** at the very bottom tip and the
**collar** at the top: the shape and the wiring are linked.

## 3. Why the filament is a coil

From [calculations §7](calculations.md):

| Quantity | Example value for a 60 W, 120 V lamp |
|---|---|
| Running current | 0.50 A |
| Hot resistance | 240 Ω |
| Cold resistance | about 16–24 Ω |

A thin wire with a short length would have too little resistance and too little
surface area. A **long, coiled tungsten wire** gives:

- enough resistance to reach 240 Ω when hot,
- a small, bright glowing area inside the Ø60 glass,
- low evaporation because it sits in inert gas.

The leads are drawn straight; the coil is drawn as a wave in 2D and should be a
helix in 3D.

## 4. Electrical checks for the drawing

- [ ] The filament is held only by the two support wires and does not touch the
      glass outline in the drawing.
- [ ] The support wires pass through the stem (pinch) and do not cross each
      other.
- [ ] The bottom contact is separated from the screw base barrel by the
      insulator gap (see the taper in `design-notes.md` §3).
- [ ] Label the two terminals in Phase 2: "HOT — bottom contact" and
      "NEUTRAL — screw shell".

## 5. Safety note

Mains voltage can kill. These notes are for reading the drawing only. Do not
build, open, modify or wire a lamp or socket for mains voltage. Any hands-on
testing in this project must use a **low-voltage DC supply**, a mock lamp
stand-in (for example, an LED and a resistor), and instructor approval.

## 6. Open questions

- What gas fill and pressure does a typical A19 use? (To research in Phase 2.)
- How does the filament length change resistance? (Research the resistivity
  formula `R = ρ·L / A` for tungsten.)
- How should the terminals be marked on a 3D assembly drawing?
