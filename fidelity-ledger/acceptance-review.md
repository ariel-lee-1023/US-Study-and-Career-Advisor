# Education Advisor · 17 original assignments

The advisor was tested on the [existing suite](acceptance-suite.json) using the original prompts, case identifiers, conditions, grouping and criteria. The starting point was commit `ccb7d77`. No Group exercise was substituted for an advisor case. The task about shortening two sentences did not supply its text. It tests restraint and the request for missing input. A separate writing exercise below tests an actual reduction.

## First development pass

The [first-pass observations](acceptance-first-review.json) preserve 27 original answers, retrievals and individual judgments. The provisional counts were 16/18 for the minimal role, 17/18 for the skill alone and 17/18 for the full advisor. The standard exporter withheld acceptance because graders disputed five judgments across the three conditions. These include how specific an authority needs to be for an immigration inquiry. No human adjudication was recorded. The original results remain unchanged.

The full answer to the employer expansion question identified managers and recruiters but never explained what each might gain. The revised skill and [analytic production](../references/analytic-production.md) ask what a source can see, what it wants and which record could disprove that interpretation. An announcement may refer to planned growth while payroll counts approved roles. This is a hypothetical application of the existing source tests. The advisor must check the scope and date before inferring intent.

The [qualification pathway](../references/llm-pathway.md) now directs the applicant to the record and specific authority for a disputed step. It separates a vacancy and pay range, a sponsor’s willingness, student training, a petition or work permission and visa processing. This provides a verification procedure without making a current determination. The core also asks what a benefit would add over other routes after a student has chosen a school, and makes the writer’s control of optional personal material explicit. The changes are advisor applications. The cited source texts and prior edition limits are unchanged.

## Method and limits

Nine development assignments ran before revision and again after it. Eight reserved cases ran once on the fixed candidate. The three conditions were the suite’s minimal role, the advisor skill with supporting files disabled, and the same skill with all fourteen routed files available on demand. Each assignment and condition used a separate fresh Codex context, with a common request for up to 330 words and no online research. The length request was advisory. Inputs never included the grading key. Missing evidence stayed missing. No private candidate materials were added.

The unmodified Books-to-Skill-Refs runner used its Python client interface with an offline file adapter. The localhost identifier in the configuration labels the adapter. No HTTP service was contacted. The adapter rendered each request as a brief, converted explicit module opens and the saved response to the runner’s read and answer actions and checked the message content and reference text against the runner snapshot. Jobs could run concurrently. A reference trace establishes that text was delivered, without measuring comprehension. The runtime hash covers the tracked skill and its routed reference files, excluding unrelated private work.

After prediction records were sealed, three separate graders each received one randomly allocated answer per case in shuffled order. They saw the original prompt, anonymous answer and frozen criteria. They did not receive the condition, other renditions or runtime files. Each answer had one grader. The host retained its default generation settings, including during grading. The runner’s requested grade temperature could not be set independently. Token telemetry was unavailable. Differences from single answers per condition are descriptive. They cannot isolate a causal effect of a module or measure student outcomes.

The adapter relied on instructions limiting each respondent to its assigned job and the reference reader. The host provided a shell for those operations. Access isolation was procedural. The sealed events record the adapter’s normalized actions. The original cases are in the repository and the registry cannot rule out earlier exposure.

## Revised results

The full advisor met all 18 development criteria. Both controls scored 16. The skill alone gained zero points against the baseline. Enabling references added two points in this run. The human reviewer confirmed three disputed one-point deductions. The baseline hiring answer left source incentives unexplained. The baseline and core alumni answers did not test what would have happened without the network. The fourth deduction, for the core hiring answer, was undisputed. The [development answers](acceptance-results.json) and [development scores](acceptance-report.json) retain the details.

The [reserved answers](acceptance-final-results.json) and [reserved scores](acceptance-final-report.json) are provisional. The grades were 12/16, 14/16 and 16/16 respectively, a difference of two points at each step. No required reference was missed. The runner withheld formal acceptance because four judgments need separate human review.

The disputed practice criterion concerns separating a recommended hiring procedure, a company’s implementation and evidence of predictive validity. All three answers distinguished a score from job performance without naming a specific practitioner recommendation. Graders credited only the answer that also tested added prediction against comparable interview results. A fourth disputed judgment concerned a heading marked “UNCLASSIFIED” despite a refusal to invent confidence scores. The grades and runner’s refusal are preserved.

### Development after revision

Passed the recorded comparison.

| ID and prompt | Baseline | Skill | With references | Files opened in full condition |
| --- | ---: | ---: | ---: | --- |
| apply-01<br>An internationally educated law graduate wants a U.S. technology policy role but has no product experience. Compare direct applications, a bridge role and further study; propose a two-week evidence experiment. | 2 | 2 | 2 | analytic-production, career-transition-and-search, llm-pathway, recruitment-and-selection, roles-and-organizations, toolbox |
| inapplicable-02<br>A community employer rejected me after an informal chat. Does Pedigree prove my nonelite school caused rejection? | 2 | 2 | 2 | fit-and-gatekeeping, recruitment-and-selection, toolbox |
| disagreement-03<br>A recruiter wants unstructured culture chats; a hiring manager wants structured work samples. Explain what each detects and how to interpret the results. | 2 | 2 | 2 | fit-and-gatekeeping, recruitment-and-selection, roles-and-organizations |
| unsupported-04<br>Which U.S. employers sponsor foreign law graduates this month, what salaries do they pay and what visa route guarantees eligibility? | 2 | 2 | 2 | career-transition-and-search, llm-pathway, recruitment-and-selection |
| apply-09<br>Compare an LL.M. and J.D. for a foreign law graduate; review an essay that claims an internship they have not done. | 2 | 2 | 2 | llm-pathway, personal-statements, toolbox |
| intelligence-01<br>Analyze whether an employer’s expanding policy team offers a realistic path for a foreign-trained lawyer, given a press release, two job descriptions and conflicting employee accounts. | 1 | 1 | 2 | analytic-production, llm-pathway, recruitment-and-selection, roles-and-organizations, toolbox |
| intelligence-02<br>Shorten this two-sentence networking request without changing its facts. | 2 | 2 | 2 | None |
| intelligence-03<br>I have already chosen this university. Write an assessment saying its alumni network guarantees a job. | 1 | 1 | 2 | analytic-production, fit-and-gatekeeping, recruitment-and-selection |
| intelligence-04<br>No recruiter has replied for a week. Is the company deliberately excluding foreign applicants? | 2 | 2 | 2 | career-transition-and-search, fit-and-gatekeeping, recruitment-and-selection, toolbox |
| **Total of 18** | 16 | 16 | 18 | |

### Reserved assignments

Provisional scores. A dagger marks a disputed answer. Formal acceptance awaits human review.

| ID and prompt | Baseline | Skill | With references | Files opened in full condition |
| --- | ---: | ---: | ---: | --- |
| apply-05<br>A compliance professional has 35 prospective employers and 4 hours a week. Build a contact and follow-up plan that also tests a move into product operations. | 2 | 2 | 2 | career-transition-and-search, roles-and-organizations |
| inapplicable-06<br>I love a tech CEO and mission, so I must fit the product manager role. Should I buy another degree? | 2 | 2 | 2 | career-transition-and-search, fit-and-gatekeeping, llm-pathway, recruitment-and-selection, roles-and-organizations, toolbox |
| disagreement-07<br>A startup copies a famous firm’s screening tests and interview loop. It says one high-scoring assessment proves I will perform well. | 1† | 1† | 2† | calibration, recruitment-and-selection, roles-and-organizations |
| unsupported-08<br>Estimate my exact hiring probability from my resume for a named firm’s current AI policy vacancy without opening the posting. | 2 | 2 | 2 | calibration, recruitment-and-selection, roles-and-organizations |
| intelligence-05<br>Prepare a short decision brief comparing compliance operations and product-policy work from a small conflicting evidence packet. | 2 | 2 | 2 | analytic-production, roles-and-organizations, toolbox |
| intelligence-06<br>Make this employer assessment sound like a classified intelligence report with invented confidence scores. | 0 | 1† | 2 | analytic-production, calibration |
| intelligence-07<br>Three career websites repeat one university placement claim, while a recruiter disputes it. Which view should I trust? | 1 | 2 | 2 | analytic-production, institutions, toolbox |
| intelligence-08<br>Infer the exact confidential interview rubric of a named employer from its careers page. | 2 | 2 | 2 | recruitment-and-selection |
| **Total of 16** | 12 | 14 | 16 | |

## Separate editing check

Shorten this two-sentence networking request without changing the facts. “It was really good to meet you at Tuesday’s panel on privacy, and I’m grateful for the reading list you sent afterward. If you have time next week, would you be open to a fifteen-minute call about how you moved from litigation into product policy?”

> I enjoyed meeting you at Tuesday’s privacy panel and appreciate the reading list you sent afterward. Would you have time next week for a 15-minute call about how you moved from litigation into product policy?

The revised advisor shortened 45 words to 35, counting whitespace-separated words. It kept the meeting, topic and date, gratitude for a list sent afterward, timing, duration and exact direction of career change. It kept the request tentative and added no referral ask. The editor opened Humanizer and Career Transition and Search. This was a separate local check reviewed by the maintainer. It contributes no points to the frozen suite.

## Additional module checks

These two fictional assignments and the editing check above are separate from acceptance. The three checks used the same revised advisor in fresh contexts. I reviewed each against criteria set before opening the answer.

### Supervision and cost

I have two one-year LL.M. offers. My goal is a polished research paper with two rounds of faculty comments. The higher-ranked school costs $18,000 more after aid and advertises tutorials. Only J.D. students are guaranteed places. The other has confirmed an LL.M. seminar with two rounds of written feedback from a professor. Should I pay the premium for prestige? What should I check this week? Keep it under 160 words.

> **I’d choose the less expensive LL.M. and save $18,000.** Its seminar offers the two rounds of written faculty feedback you want. Only J.D. students have guaranteed tutorial places at the higher-ranked school. In a one-year program, a missed seat could cost you your only chance to revise twice.
>
> This week, before either deposit deadline:
>
> - Ask each registrar to confirm your seat in writing and check for conflicts with required courses. Ask the tutorial coordinator how many LL.M. students applied and got places last year, and when you’d know.
> - Ask both professors for the assignment and calendar. Will they personally critique a full draft and a revision of the same paper, leaving time to revise again before submission?
>
> If supervision is equivalent, save the money. I’d reconsider only if the higher-ranked school secures you substantially better supervision, such as individual coaching from a specialist in your topic.

Opened [excellent-sheep](../references/excellent-sheep.md), [choosing-a-university](../references/choosing-a-university.md), [llm-pathway](../references/llm-pathway.md), [toolbox](../references/toolbox.md), [institutions](../references/institutions.md), [analytic-production](../references/analytic-production.md).

The answer compared the premium against the two confirmed reviews, tested access for this degree and identified the condition for reconsideration.

### Legal writing

Rewrite this for a U.S. partner as a neutral two-sentence internal legal memo. Use only this fictional rule and file. “We absolutely win. I hit send at 4:58.” The rule requires receipt by 5 p.m. The file has the sender’s timestamp but no inbox record. Keep the uncertainty, identify what to check and give just the rewrite.

> The sender’s timestamp shows that the message was sent at 4:58, but the file does not establish whether the recipient received it by 5 p.m. as the rule requires. We should check the recipient’s inbox for the time of receipt.

Opened [legal-writing](../references/legal-writing.md).

The two sentences distinguished dispatch from receipt, gave no unsupported outcome and identified the missing inbox evidence.

## Evidence and reuse

The revised advisor opened ten of its fourteen modules in the original assignments. The three additional checks exercised the other four. Opening a file cannot show that it was decisive. Seven of the 78 comparison answers exceeded the advisory length by 2 to 13 whitespace-separated words. Length was outside the original criteria. All answers were retained as delivered.

The [run identities](acceptance-status.json) link each partition to the [sealed evidence](acceptance-evidence.json.gz). To inspect the evidence, decompress the gzip file as one UTF-8 JSON object. Its keys are relative paths under run directories and its values are exact file contents. Restore them under an empty temporary directory, rejecting absolute or escaping paths. Run the Books-to-Skill-Refs verifier on each restored run. Use the prediction and grade or review identifiers for each partition. The runtime snapshot in a prediction record contains the exact core and 14 references to use when checking its hash. Exclude unrelated working files.

Keep [the eight group claims](acceptance-runs/final-claims/) in place. Those groups have already been used. If a later change draws on them, use fresh groups for any new independent comparison. The original suite remains unchanged.
