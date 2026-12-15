# No Bullshit Research: Worked Examples

Three finished outputs: one per mode, and one edge case, so the shape is unambiguous.

## Contents

- Example 1: Answer mode
- Example 2: Check mode
- Example 3: Quick check that switches to full, with a claim that can't be verified
- Why these shapes work

- **Example 1 (Answer mode)** is illustrative: its sources are placeholders, marked as such. The *structure* is the point.
- **Example 2 (Check mode)** is a real check run on 30 November 2026 with real, fetched sources. Facts in it can change after that date; the method is the point.
- **Example 3 (edge case)** is illustrative, with placeholders like Example 1: a quick check that switches to full scope because sources disagree, and a quote that can't be verified after three searches.

---

## Example 1: Answer mode

### Prompt

> "What's the current state of AI-assisted design tooling for product teams? Is it actually production-ready yet?"

### Answer

🟡 **Bottom line:** AI design tooling is production-ready for early-stage and front-of-funnel work, but claims of full end-to-end production readiness don't hold up. Repeat the specifics below, not a blanket "it's ready."
**Confidence:** ✅ 3 verified · ❓ 2 partial · 🧠 1 inferred · ⚠️ 1 unverified
**Freshness:** checked 2026-07-02 · newest source 2026-06 · oldest cited 2025-11 · topic velocity: high

**Where it's genuinely working.** Front-of-funnel generation (first drafts, scaffolding a design system from a spec, exploring directions) is the strongest area, with vendors shipping dedicated workspaces rather than one-off chat outputs. [1]

**Where the claims outrun reality.** "End-to-end production-ready UI from one prompt" is marketing, not observed practice; independent write-ups describe strong first drafts that still need a designer to close the gap on intent and edge cases. [2] Some vendor pages advertise features that their own current changelogs don't yet list. [3] ❓ *partial*

**Adoption.** A majority of surveyed design teams report using AI somewhere in their workflow, though the figure varies by how "use" is defined, and the survey was run by a tool vendor. [4] ❓ *partial*

**What this implies for a team deciding now.** Given that generation is strong but hand-off and edge-case coverage still need a human, the lowest-risk pattern is AI at the front of the funnel with designers owning the quality gate, rather than betting a client deliverable on one-shot output. 🧠 *inferred (from [1] and [2])*

**One thing I couldn't pin down.** A reliable, current figure for how much AI tooling changes design-cycle time: the numbers in circulation trace back to vendor blogs without a stated methodology. ⚠️ *unverified*

#### Sources

| # | Source (author / org, published) | Status | Passage | Backs |
|---|---|---|---|---|
| 1 | *[placeholder] Vendor design-workspace launch, Org, 2026-04* | ✅ fetched | *"[words from the page]"* | front-of-funnel generation is the strongest area |
| 2 | *[placeholder] Independent hands-on review, Author, 2026-06* | ✅ fetched | *"[words from the page]"* | first drafts need a designer to finish |
| 3 | *[placeholder] Vendor feature page vs changelog, Org, 2026-05* | ❓ vendor self-claim only | *"[words from the page]"* | advertised-vs-shipped feature gap |
| 4 | *[placeholder] Industry survey, Vendor, 2025-11* | ❓ vendor-funded, "use" undefined | *"[words from the page]"* | majority-adoption figure |

#### 🔎 Verification Log

**✅ Verified:** front-of-funnel generation as the strongest area [1]; first drafts still need a designer [2].
**❓ Partial:** advertised-vs-shipped gap [3] rests on a single vendor comparison; adoption majority [4] is vendor-funded and depends on how "use" is defined.
**🧠 Inferred:** the "AI at front, human at the gate" recommendation, reasoned from [1] + [2], not stated in either.
**⚠️ Unverified:** cycle-time improvement figures: only vendor blogs, no methodology.
**❌ Contradicted:** none.
**🗑️ Dropped:** a specific "X% faster" stat I initially planned to cite; traced only to an AI content farm, so removed.
**↔️ Counter-evidence searched:** "AI design tools production failures 2026," "AI generated UI accessibility problems 2026": two critical reviews, both consistent with [2].
**🔁 Searches before giving up on the cycle-time figure:** "AI design tooling cycle time study," "design velocity AI measured methodology," "site:nngroup.com AI design productivity": none returned a primary source with a stated method.

---

## Example 2: Check mode

### Prompt

> "Fact-check this paragraph from my LinkedIn post before I publish it:
> *The European Accessibility Act has applied since 28 June 2025. It covers online shops, banking and e-books, among others. In practice it means WCAG 2.2 Level AA requirements for the screens we design every day. My skill gives you a report with all 55 criteria.*"

### Check

🟡 **Bottom line:** fix one sentence before publishing. The dates and scope hold; "it means WCAG 2.2 AA" is half right: the law doesn't name WCAG, and the standard that does name 2.2 isn't legally in force yet.
**Claims:** 5 checked · ✅ 3 · ❓ 1 · ⚠️ 1 · 1 not checkable
**Freshness:** checked 2026-11-30 · newest source 2026-09-18 · oldest cited 2019-06 (the law itself)

#### To fix

| # | Claim (as written) | Verdict | What the sources say | Fix |
|---|---|---|---|---|
| 1 | "In practice it means WCAG 2.2 Level AA requirements" | ❓ | The directive never names WCAG; conformity comes through a harmonised standard cited in the Official Journal [1]. EN 301 549 V4.1.1, published 2 Sep 2026, references WCAG 2.2 AA, but it isn't cited yet, so V3.2.1 (WCAG 2.1) is still the cited one [2][3][4]. The expected citation date differs by source [2][3]. | "The law doesn't name WCAG. The new EN 301 549 standard, published in September 2026, points to WCAG 2.2 Level AA and takes legal effect once it's cited in the EU's Official Journal." |
| 2 | "all 55 criteria" | ⚠️ | WCAG 2.2 adds 2 Level A and 4 Level AA criteria and removes 4.1.1 [5]. The base count from WCAG 2.1 couldn't be fetched in this session, so 55 isn't confirmed here. | Keep, after checking the count against the W3C spec. |

✅ Verified: has applied since 28 June 2025 [6][7] (transition periods to 2030 for some existing products and contracts [1]) · covers banking ("consumer banking services") [6] · covers online shops and e-books ("e-commerce services", "e-books and dedicated software") [6]
Not checkable: "My skill gives you a report" (a claim about the author's own product).

#### Corrected sentences

- Before: *In practice it means WCAG 2.2 Level AA requirements for the screens we design every day.*
- After: *The law doesn't name WCAG. The new EN 301 549 standard, published in September 2026, points to WCAG 2.2 Level AA for the screens we design every day, and takes legal effect once it's cited in the EU's Official Journal.*

#### Sources

| # | Source (author / org, published) | Status | Passage | Backs |
|---|---|---|---|---|
| 1 | [Directive (EU) 2019/882, full text (PDF)](https://www.legislation.gov.uk/eudr/2019/882/body/adopted/data.pdf), EU, 2019-06 | ✅ fetched, searched for "WCAG": no match | "shall be presumed to be in conformity with the accessibility requirements" (Art. 15) | no WCAG; harmonised standards; Art. 32 transition to 2030 |
| 2 | [EN 301 549 published](https://nda.ie/news/en301549-published#:~:text=now%20reference%20WCAG%202.2%20Level%20AA%20instead%20of%20WCAG%202.1), National Disability Authority (Ireland), no date shown | ❓ fetched, no page date | "now reference WCAG 2.2 Level AA instead of WCAG 2.1" | V4.1.1 and WCAG 2.2; citation expected 16 Dec 2026 |
| 3 | [EN 301 549 v4.1.1 is final](https://www.deque.com/blog/en-301-549-v4-1-1-is-final-what-changed-what-it-means-and-what-you-should-do/#:~:text=this%20date%20has%20been%20changed%20to%20January%2022%2C%202027), Deque (accessibility vendor), 2026-09-08 | ✅ fetched, vendor | "this date has been changed to January 22, 2027" | published 2 Sep 2026; citation date |
| 4 | [European Accessibility Act ICT standards update](https://www.dwt.com/insights/2026/09/european-accessibility-act-ict-standards-update), Davis Wright Tremaine (law firm), 2026-09-18 | ✅ fetched | "align with WCAG version 2.2 (WCAG 2.2), Level A and AA" | V4.1.1 and WCAG 2.2 |
| 5 | [What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/#:~:text=4.1.1%20Parsing%20is%20obsolete%20and%20removed%20from%20WCAG%202.2), W3C, 2023-10-05 | ✅ fetched | "4.1.1 Parsing is obsolete and removed from WCAG 2.2" | the 55-criteria count |
| 6 | [Directive (EU) 2019/882, Chapter I](https://www.legislation.gov.uk/eudr/2019/882/chapter/I#:~:text=services%20provided%20to%20consumers%20after%2028%20June%202025), EU, 2019-06 | ✅ fetched, legal text | "services provided to consumers after 28 June 2025" | date and scope |
| 7 | [Accessibility of goods and services](https://www.consilium.europa.eu/en/policies/accessibility-goods-services/), Council of the EU, reviewed 2025-06-26 | ✅ fetched, official guidance | "The act is applicable as of 28 June 2025." | date |

#### 🔎 Verification Log

**✅ Verified:** application date [6][7]; banking, e-commerce and e-books in scope [6]; the directive doesn't name WCAG [1].
**❓ Partial:** claim 1 as written: the direction is right, but the legal effect is pending. V4.1.1 being published and referencing WCAG 2.2 AA [2][3][4]: three reports of one ETSI publication, and the ETSI document itself couldn't be fetched, so one origin.
**🧠 Inferred:** none.
**⚠️ Unverified:** the 55-criteria count, because the WCAG 2.2 spec page wasn't fetchable in this session. Also the date V4.1.1 will be cited: sources disagree (NDA: "expected on 16 December 2026" [2]; Deque: "changed to January 22, 2027" [3]), so the fix gives no date.
**❌ Contradicted:** none.
**🗑️ Dropped:** none.
**↔️ Counter-evidence searched:** for claim 1, "European Accessibility Act requires WCAG 2.2 harmonised standard EN 301 549 V4.1.1 2026." This found V4.1.1, which turned a first draft verdict of ❌ ("the standard is based on WCAG 2.1") into ❓. For claim 2, the directive's transitional article (Art. 32): consistent, adds the 2030 note.
**🔁 Searches that failed:** "etsi.org EN 301 549 V4.1.1 (2026-09) pdf" (found only a 2025 draft, V4.1.0); "site:w3.org WCAG 2.2 number of success criteria level A AA" (no page states the total).

---

## Example 3: Quick check that switches to full, with a claim that can't be verified

### Prompt

> "Quick check before I forward this to the team: *[Vendor] cut the price of its Pro plan to [new price] per user from [date]. Its CEO said: "[quote]".*"

The person asked for quick, and the text has 2 checkable claims, so the check starts in quick scope.

### What happened during the check

- The price claim: the vendor's pricing page [1] shows the new price, but the vendor's own billing help page [2], updated later, says the new price applies only to new customers and existing ones keep the old price until renewal. Two first-party sources disagree on a key claim in a way that changes the answer (the team may read it as "our bill drops"). That is a switch condition, so the report becomes full scope.
- The quote: not on the vendor's blog, press page or the CEO's public profile. Three different searches (below) found it only in one unsigned aggregator post with no link to where it was said. An aggregator is not citable, so the quote ends ⚠️ Unverified, not ❌: nothing says the CEO didn't say it, only that no citable source shows it.

### Check

🟡 **Bottom line:** fix 1 sentence and remove the quote before forwarding.
*Switched from quick to full: the vendor's two pages disagree on who gets the new price.*
**Claims:** 2 checked · ❓ 1 · ⚠️ 1
**Freshness:** checked [today's date] · newest source [date of 2] · oldest cited [date of 1] · topic velocity: high (pricing)

#### To fix

| # | Claim (as written) | Verdict | What the sources say | Fix |
|---|---|---|---|---|
| 1 | "cut the price of its Pro plan to [new price] per user from [date]" | ❓ | The pricing page shows [new price] [1]; the billing help page says it applies to new customers, and existing ones keep [old price] until renewal [2]. | "[Vendor] lists the Pro plan at [new price] per user for new customers from [date]; existing customers keep [old price] until renewal." |
| 2 | "Its CEO said: "[quote]"" | ⚠️ | No citable source shows the quote; the only match is an unsigned aggregator post. | Remove, or ask the person who shared it where it was said. |

#### Corrected sentences

- Before: *[Vendor] cut the price of its Pro plan to [new price] per user from [date].*
- After: *[Vendor] lists the Pro plan at [new price] per user for new customers from [date]; existing customers keep [old price] until renewal.*
- Before: *Its CEO said: "[quote]".*
- After: (removed)

#### Sources

| # | Source (author / org, published) | Status | Passage | Backs |
|---|---|---|---|---|
| 1 | *[placeholder] Pricing page, [Vendor], [date]* | ✅ fetched, first-party | *"[words from the page]"* | the new price |
| 2 | *[placeholder] Billing help page, [Vendor], [later date]* | ✅ fetched, first-party | *"[words from the page]"* | new customers only; old price until renewal |

#### 🔎 Verification Log

**❓ Partial:** claim 1: the price is right, the scope ("cut the price") is wider than the vendor's own help page [2].
**⚠️ Unverified:** the CEO quote: no citable source after three searches.
**🗑️ Dropped:** the aggregator post as a source for the quote: no author, no link to the origin.
**↔️ Counter-evidence searched:** for claim 1, "[Vendor] Pro price existing customers [current year]": found [2], which changed the verdict from ✅ to ❓.
**🔁 Searches before giving up on the quote:** "[exact quote in quotation marks]"; "[CEO name] [topic] interview [current year]"; "site:[vendor domain] [two key words from the quote]".

### Why this shape

- The **switch line** sits under the bottom line, so the person knows why they got a longer report than they asked for.
- The **quote stays ⚠️, not ❌**: not finding a source is not evidence that it's false. The log shows the three searches, so the person can judge the gap or point to a source they know.
- The **counter-evidence search** found the page that changed the verdict, as in Example 2.

---

## Why these shapes work

- The **snapshot** lets the person decide in ten seconds whether it's safe to repeat or publish.
- **Verified claims carry no inline chip** in Answer mode, so the eye goes straight to what needs care. In Check mode, the claims to fix come first with a corrected sentence, and the verified ones fold into one line, so the person sees what to change before what passed.
- The **passage column** and the **text-fragment links** let anyone check a claim in one click, without trusting the summary.
- The **counter-evidence line** is where Example 2 changed its verdict: the first search supported "WCAG 2.1," and the search against it found the September 2026 standard.
- The **log** is a receipt, including the failed searches and the sources that disagree: proof the gaps are real gaps, not laziness.
