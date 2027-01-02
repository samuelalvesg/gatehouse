# Evidence ledger: rule, evidence, clause, source of reading

Purpose: make it easy to move a rule from B or C to A. When the owner (or anyone with a licence) checks a clause, record the clause and who checked it here; never paste the text (ISA restricts use of its standards in AI tools). "Source of reading" says how we know. Reading date 2026-12-23 unless noted.

| Rule id | Evidence now | Clause | Source of reading | Would upgrade with |
|---|---|---|---|---|
| CL-1 to CL-8, ER-1, ER-3, AL-13, HM-1 (emphasis), HM-8 (gradients) | B | ISA-101.01 5.2.1.2 | Summary of the clause; text not read | The clause text, read by a licence holder |
| HM-2, HM-11 to HM-14, AL-18 | B | ISA-101.01 6.3 (6.3.1 to 6.3.4) | Same | - |
| HM-1 grey-first style, CL-9, HM-3 to HM-7, HM-9, HM-10 | B/C | not confirmed | Public TOC and vendor how-tos | ISA-101.01 clauses on style guide and display design (owner can read) |
| CL-10, 9.x contrast | A | WCAG 1.4.3, 1.4.11, 2.3.1, 1.4.1 | W3C text read | - |
| SY-10 tag letters, SY-11, SY-12 | B | ISA-5.1, clause not confirmed | Public engineering summary; ANSI blog abstract | ISA-5.1 letter table and symbol clauses; ISA TR5.1.02/03 |
| SY-11 symbols (valves, pump, tank) | B | ISO 10628-2 / ISO 14617, clause not confirmed | ISO abstract only | ISO 10628-2 symbol table |
| CL-11 regional conflict, IEC meanings | B | IEC 60073, IEC 60204-1, clause not confirmed | Vendor guides (viox.com), catalogue entries | IEC 60073 colour table |
| Pipe service tint (optional) | B | ASME A13.1, table not read | Vendor and slide summaries; ANSI blog says the 2023 edition revised the colour table | ASME A13.1 colour table |
| AL-14, AL-15 priority colours, flashing only for unacknowledged | B/C | ISA-18.2, clause not confirmed | Vendor how-to (Tatsoft), practice articles | ISA-18.2 and EEMUA 191 alarm display clauses |
| SY-13 two-triangle valve model, transit and stall logic | C (command/feedback logic B) | none | Own design; Rockwell PlantPAx PVLV/PAO docs for limit-switch failure, stall, fail position | Site valve-control philosophy |
| SA-2 quality severity | A | OPC UA Part 4 7.34.1 | Spec page read (first 100000 characters of the page) | Sub-code table in 7.38 |
| Palettes, contrast numbers, colour-blind check | C (measured) | none | Computed 2026-12-23 with a script (Machado 2009 matrices, CIE76) | Usability test with operators (CL-5) |

Add a row for every new check; say whether the clause number was seen in the text or in a summary.
