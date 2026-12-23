# Bill of Materials — Lightbulb Assembly

Item numbers match the parts list on drawing
[LB-002](../drawings/LB-002_Lightbulb_ComponentBreakdown.pdf) and the callouts
on that sheet. Quantities are per **one** lamp assembly.

| Item | Part name | Qty | Nominal size | Material (typical) | Function |
|---|---|---|---|---|---|
| 1 | Glass envelope | 1 | Ø60 × 83 mm high (above base); wall 0.5–1.0 mm | Clear soda-lime or borosilicate glass | Holds the inert gas, protects the filament, lets light out |
| 2 | Coiled filament | 1 | Span 26 mm at y = 76; graphic 6 waves | Tungsten wire | Glows white-hot when current passes through it |
| 3 | Support wires | 2 | 34.9 mm long; from stem top to filament ends | Nickel / copper-clad steel | Hold the filament in place and carry current to it |
| 4 | Glass stem (pinch) | 1 | Ø4.4 mm tube, pinch at y = 42 | Glass, same type as envelope | Seals the lead wires where they enter the base |
| 5 | Screw base, E26 | 1 | Ø26 barrel, Ø28 collar, 27 mm high | Zinc-plated steel or aluminum shell, glass insulator | Screws into the socket; one side of the circuit |
| 6 | Bottom contact | 1 | Ø10 dome, 6 mm high | Solder-coated brass or aluminum | Second side of the circuit; touches the socket contact |
| — | Lead wires (not drawn) | 2 | From stem into base | Copper, insulated or bare | Connect the support wires to the base and contact |
| — | Inert gas fill (not drawn) | — | Argon / nitrogen mix | Gas | Slows filament evaporation and keeps the glass clear |

## Notes

- **Only items 1–6 are drawn.** The lead wires and the gas fill are listed for
  completeness and will be added when the model moves to 3D.
- **Materials are typical industry values**, not specs for a specific product.
  They show what each part is made of and why.
- **Quantities** match the parts list on LB-002. If a part is added or removed,
  update this table, the LB-002 parts list in `tools/generate_blueprints.py`
  and the callouts on the sheet together.
- **No cost data** is listed. This is a drawing study, not a purchasing list.

## Drawing-to-BOM check

| BOM item | LB-002 callout | On LB-001? | Native CAD |
|---|---|---|---|
| 1 Glass envelope | 1 | Yes — outline and callout | `Lightbulb_Front_02.dwg` |
| 2 Coiled filament | 2 | Yes — callout | `Lightbulb_Front_02.dwg` |
| 3 Support wires | 3 | Shown, not called out | `Lightbulb_Front_02.dwg` |
| 4 Glass stem (pinch) | 4 | Shown, not called out | `Lightbulb_Front_02.dwg` |
| 5 Screw base, E26 | 5 | Yes — Ø26 dimension and callout | `Lightbulb_Front_02.dwg` |
| 6 Bottom contact | 6 | Shown in the Ø26 base detail | `Lightbulb_Front_02.dwg` |
