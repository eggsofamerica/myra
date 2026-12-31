import json
S_RULING = """**What it is:** A December 30, 2026 ruling by Administrative Law Judges Nicholas Planty and Anthony Belsito adopting a protective order for confidential information in the Niagara Mohawk (National Grid) electric and gas rate cases, 26-E-0849 and 26-G-0850 [d1 p. 1]. It is procedural and does not address rates or revenue requirements.

**Key points:**
- **Claiming protection:** A party submitting confidential material must give the judges a written request identifying the information, explaining how it meets FOIL exemption criteria, and naming recipients; served on all parties [d1 p. 3].
- **Filed documents:** Testimony, exhibits and briefs containing protected information need matching confidential and redacted versions; parties using another party's protected information must confer to minimize redactions [d1 p. 4].
- **Access:** Open to parties that are not competitors of, and have no adverse business interest to, the provider, once they file and serve a signed acknowledgment [d1 p. 4]. Outside consultants must also sign; DPS Staff, state agencies and municipalities need not, but remain bound [d1 p. 5].
- **Refusals:** A provider with a good-faith belief that a party is ineligible may withhold information, with written justification to the judges and that party [d1 p. 5].
- **Challenges:** Parties may contest confidentiality claims; the judges then set a briefing deadline [d1 p. 6]. Information ruled non-confidential stays protected until appeals are exhausted and 15 days pass after the final determination [d1 p. 7].
- **Violations:** Sanctions may include limiting or ending participation in the cases [d1 p. 7].

**Decision:** The attached protective order is adopted [d1 p. 1]. Initial protection is not a substantive ruling that information qualifies under FOIL, and parties may still contest confidentiality or admissibility [d1 p. 8].

**Deadlines:** No calendar dates stated. Protected information must be destroyed within one year after the proceedings end, unless the law or the provider permits retention [d1 p. 7].

**Why it matters:** Non-government intervenors must file the acknowledgment before they can see protected material [d1 p. 4-5]."""
S_P1 = """**What it is:** Central Hudson's semi-annual status report on its Phase 1 local transmission and distribution projects, filed December 30, 2026 under Ordering Clause 2 of the Commission's February 11, 2021 Phase 1 order [d2 p. 1]. It covers 2026 spending through November, and cumulative spending since January 2025 against 2025-2028 rate case approvals [d1 p. 1-2].

**Key points:**
- **Transmission:** Six projects with estimated benefits of 32 to 102 MW each (379 MW summed). By our addition, 2026 spending is about $12.3M against an $18.3M budget, and cumulative spending is $31.9M of $84.0M approved [d1 p. 1].
- **Largest transmission gap:** The HG Line (Honk Falls-Neversink, 53 MW, 2029) has spent $3.706M of $37.769M approved [d1 p. 1].
- **Transmission in-service dates:** H & SB Line 2025; SK Line and P & MK 115kV 2027; HG 2029; 5 Line 2030; Q Line 2031 [d1 p. 1].
- **Distribution:** Sixteen projects and programs. By our addition, 2026 spending is about $18.3M against a $21.4M budget, and cumulative spending is $37.6M of $75.5M approved [d1 p. 2].
- **Only change noted from the prior report:** The in-service date for the Maybrook transformer upgrade (24 MW) was adjusted and is now listed as 2029, due to delays acquiring property for the new station. It has spent $3.444M of $11.164M approved [d1 p. 2].
- **Over approved amounts to date:** SK Line (+$2.198M), DA/DMS (+$2.505M), Greenfield Road (+$0.908M) and 5kV aerial cable (+$0.146M). The report attributes project variances to timing [d1 p. 1-2].

**Request:** Informational report; no request.

**Deadlines:** None stated.

**Why it matters:**
- Cumulative spending is under half of the 2025-2028 rate case approvals, by our addition, and several larger projects have in-service dates of 2029 or later [d1 p. 1-2].
- The report tracks local grid upgrades by MW benefit or impact, but does not quantify bill impacts or CLCPA progress."""
S_P2 = """**What it is:** Central Hudson's semi-annual status report on its Phase 2 Area of Concern transmission upgrade, filed under Ordering Clause 3 of the Commission's February 16, 2023 order approving Phase 2 upgrades [d1 p. 1]. It covers one project, the NC Line: a rebuild of the North Catskill-Coxsackie line to 115 kV standards, to be operated at 69 kV [d2 p. 1].

**Key points:**
- **Cost:** The current estimate is $26.5 million, up $10.8 million (about 69%, calculated) from the $15.7 million submitted in Q1 2022 [d2 p. 1].
- **Schedule:** The projected in-service date is 2030, versus 2029 initially. The report gives no reason for the change [d2 p. 1].
- **Benefit:** The estimated project benefit is 42.3 MW [d2 p. 1].
- **Spending:** 2026 costs through November were $0.231 million against a $0.307 million budget. Total spending to date is $0.244 million, leaving about $26.26 million of the estimate unspent [d2 p. 1].
- **Status:** Detailed engineering and design has begun [d2 p. 1].
- **Cost drivers:** Higher equipment, material and construction costs; more custom-engineered structures than the largely one-for-one rebuild first assumed; and additional wetlands, which require more access matting and stormwater controls [d2 p. 1].

**Request:** Informational report; no request.

**Deadlines:** None stated.

**Why it matters:**
- The increase exceeds the -25%/+50% accuracy range attached to the 2022 order-of-magnitude estimate, whose upper bound would be about $23.6 million (calculated) [d2 p. 1].
- With less than 1% of the estimate spent (calculated) and detailed design only started, nearly all project spending is still ahead [d2 p. 1]. The filing does not address cost recovery or ratepayer impacts."""
lines = [
 "26-G-0850 / 26-E-0849 Niagara Mohawk rate cases: ALJs adopted joint protective order",
 "20-E-0197 Transmission planning: Central Hudson NC Line cost up 69% to $26.5M, in-service slips to 2030",
]
ops = [
 {"op":"summary","fs":"401012","text":S_RULING,"pages":10,"scope":"full","sugg":[]},
 {"op":"summary","fs":"401009","text":S_RULING,"pages":10,"scope":"full","sugg":[]},
 {"op":"summary","fs":"401006","text":S_P1,"pages":3,"scope":"full","sugg":[]},
 {"op":"summary","fs":"401007","text":S_P2,"pages":2,"scope":"full","sugg":[]},
 {"op":"narrative","c":"26-G-0850","id":"1meJ7-0NdWqhJIAFTCC1lfzQbnzm69lhBmejxvSjF3tA","url":"https://docs.google.com/document/d/1meJ7-0NdWqhJIAFTCC1lfzQbnzm69lhBmejxvSjF3tA/edit?usp=drivesdk&ouid=112574375426381436472","excerpt":"New Commission-initiated NMPC gas rate case; ten NMPC filings Dec. 28. ALJs adopted a joint protective order Dec. 30; no schedule yet and the revenue request has not been read."},
 {"op":"narrative","c":"26-E-0849","id":"1UTkq7hoWkgh-KoIWdL8ZN6EvJiCDdRWq7jnqsxJE1pI","url":"https://docs.google.com/document/d/1UTkq7hoWkgh-KoIWdL8ZN6EvJiCDdRWq7jnqsxJE1pI/edit?usp=drivesdk&ouid=112574375426381436472","excerpt":"New Commission-initiated NMPC electric rate case; twelve NMPC filings Dec. 28. ALJs adopted a joint protective order Dec. 30; no schedule yet and the revenue request has not been read."},
 {"op":"new_case_note","c":"26-E-0855","note":"Village of Ilion municipal electric minor rate increase; small utility","routine":True},
 {"op":"digest","date":"2026-12-31","url":"https://docs.google.com/document/d/1jiN12FraCVmPHPhTwxPPntp5KPo_6c-WU_169oZ25p0/edit?usp=drivesdk&ouid=112574375426381436472","title":"MyRA digest — Thursday, December 31, 2026","lines":lines},
 {"op":"ack","upTo":84},
]
json.dump({"ops":ops},open("/home/claude/myra/work/ops.json","w"),ensure_ascii=False)
