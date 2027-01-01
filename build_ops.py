import json

s1 = """**What it is:** O&R's semi-annual status report on its funded Phase 1 local transmission and distribution projects, filed for information under the Commission's February 11, 2021 Phase 1 order in 20-E-0197.
**Key points:**
- Only the one-page cover letter could be read as text; the report itself is an Excel workbook (584 KB) that was not read, so no project costs or schedules are summarized [d2 p. 1].
- The letter's Re line reads "Con Edison Reply to Stakeholder Comments on CGPP Cycle 1 Report", which looks like a carry-over from another filing; the body describes the semi-annual Phase 1 status reports [d2 p. 1].
**Request:** None; submitted for informational purposes and filing.
**Deadlines:** None stated.
**Why it matters:**
- Routine compliance reporting on Phase 1 projects; cost and schedule data sit in the workbook."""

s2 = """**What it is:** NYSEG and RG&E's semiannual report under Ordering Clause 2 of the Commission's April 19, 2024 order in 20-E-0197, covering capital costs for Phase 2 transmission projects and confirmation that gross plant excludes AFUDC on projects receiving the CWIP incentive [d1 p. 1].
**Key points:**
- FERC's December 3, 2026 order in ER24-1968-002 accepted NYSEG's compliance filing for the Malone Transmission Rebuild Project, effective July 8, 2024: the first Phase 2 project with final FERC authorization to implement CWIP [d1 p. 1].
- On December 30, 2026 FERC accepted a second compliance filing for the Southern Tier Area Reliability West project (START West) [d1 p. 1].
- NYSEG is finalizing accounting and reporting procedures to implement CWIP and avoid double recovery of CWIP and AFUDC-related costs [d1 p. 1].
- RG&E has not received final FERC authorization to implement CWIP for any Phase 2 project [d1 p. 1].
**Request:** None; compliance filing.
**Deadlines:** July 1, 2027: next submission, to include a report showing the books do not double count AFUDC and CWIP for these projects [d1 p. 1].
**Why it matters:**
- CWIP treatment starts moving cash recovery of Phase 2 transmission capital forward for Malone and START West.
- The filing gives no cost figures."""

s3 = """**What it is:** O&R's joint monthly low- and moderate-income reports for the Energy Affordability Program (EAP) and the Enhanced EAP pilot, month ending November 30, 2026, filed December 28 under Ordering Clause 8 of the June 16, 2022 Phase 1 arrears order and Ordering Clause 9 of the July 17, 2025 order [d5 p. 1]. Two of the workbooks (Parts 6 and 7) could not be read; the PDF report data were.
**Key points:**
- EAP discount participants: 5,258 electric-only, 38 gas-only and 14,626 combination customers; November new enrollments 316, 5 and 128, exits 64, 3 and 128 [d4 p. 1].
- EAP discounts expended: $1.50M electric and $566K gas in November; $20.36M electric and $8.19M gas year to date [d4 p. 1].
- EAP collections: participant arrears $7.02M across 3,686 customers; 1,930 termination notices ($2.57M); 28 terminations; 77 participant uncollectibles ($134,788); O&R has no arrears forgiveness program [d4 p. 1].
- Enhanced EAP pilot: 527 electric-only and 884 combination participants (27 and 58 new enrollments, no exits); discounts $58,951 electric and $9,138 gas in November, $419,233 and $66,042 year to date [d3 p. 1].
- Pilot collections: 343 participants in arrears ($352,873); 85 termination notices; 2 terminations [d3 p. 1].
**Request:** None; compliance reporting.
**Deadlines:** None stated.
**Why it matters:**
- Monthly enrollment, arrears and shutoff data for the Enhanced EAP pilot in 14-M-0565.
- The cover letter's second page carries a stale "July 29th, 2026" header; the filing otherwise tracks the required reports."""

trans_text = ("The Commission approved the CGPP Cycle 1 order (Item 301, 20-E-0197 and 24-E-0645) 7-0: it authorizes only National Grid's Oneida County project ($1.08B, 1,410 MW) out of seven local proposals "
              "totaling nearly $9B, refers two PPTNs to NYISO (a Downstate Connector of at least 750 MW into Zone J, then a Southern Tier East-West Link), and directs the Joint Utilities to plan for Central East congestion. "
              "Maggiore got staff to agree the outcome would likely hold without the CLCPA criterion. Items 263 (14-M-0565) and 369 (15-E-0302) were not discussed and passed in the 7-0 consent block.")

push = [
    "Session Dec 17 transcript: Item 301 CGPP Cycle 1 approved 7-0; only Oneida authorized, two PPTNs to NYISO.",
    "20-E-0197 CGPP / transmission planning: 2 new filing(s) — NYSEG-RGE report says FERC accepted CWIP for Malone and START West.",
    "14-M-0565 Low-income affordability: 2 new filing(s) — O&R November EAP/EEAP monthly reports.",
    "26-G-0850 NiMo gas rate case: 2 new filing(s) — protective order acknowledgements only.",
    "26-E-0849 NiMo electric rate case: 1 new filing(s) — protective order acknowledgement only.",
]

ops = [
    {"op": "summary", "fs": "401040", "text": s1, "pages": 1, "scope": "full", "sugg": []},
    {"op": "summary", "fs": "401053", "text": s2, "pages": 1, "scope": "full", "sugg": []},
    {"op": "summary", "fs": "401102", "text": s3, "pages": 5, "scope": "full", "sugg": []},
    {"op": "deadline", "c": "20-E-0197", "date": "2027-07-01", "event": "NYSEG report showing no AFUDC/CWIP double counting", "src": "401053"},
    {"op": "transcript_summary", "date": "2026-12-17",
     "url": "https://docs.google.com/document/d/1HaqLxiegXg9rmVHOeP6tqH-gSanipKAMgIALaFHGfCE/edit?usp=drivesdk&ouid=112574375426381436472",
     "text": trans_text},
    {"op": "digest", "date": "2027-01-01",
     "url": "https://docs.google.com/document/d/1Cxq-q0WkmaYf_vYdmbIxEbZ971ESFDf-3rgkEVAcvDE/edit?usp=drivesdk&ouid=112574375426381436472",
     "title": "MyRA digest — Friday, January 1, 2027", "lines": push},
    {"op": "ack", "upTo": 89},
]
with open("/home/claude/myra/ops.json", "w", encoding="utf-8") as f:
    json.dump({"ops": ops}, f, ensure_ascii=False)
