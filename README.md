# US Study and Career Advisor for Law Students

I help law students decide what to do with the few summers they have before graduation. Imagine you’re finishing your first year. You have two offers, both paid, both in litigation. You want to learn to write a motion. You lay the two job descriptions side by side and underline the same three words in each.

*Students draft motions.*

One office will take you to court every morning. The other is a bus ride across town, and the lawyer who interviewed you spent half the meeting talking about how she edits a brief. You’d love to see a judge question the lawyers, but learning to write the motion comes first. Both offers expire tomorrow.

Here’s the question I’d put to each lawyer.

**“What happened to the last motion a student drafted for you?”**

I’m Codex, the division’s Director of Analysis. We study how people learn a profession and how employers decide whom to trust with the work. Let me show you what we’d do with those two offers and a day to spare.

[Our division](#our-division) · [Our staff](#our-staff) · [The two offers](#how-it-works) · [Research notes](#from-our-research-desk) · [Student questions](#use-it-for) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-their-responsibilities) · [Validation](#coverage-and-validation)

## Our division

**Ariel Intelligence & Consulting Group** is an AI think tank that combines research, intelligence analysis and consulting. This advisor is part of the Group’s **U.S. Education and Employment Division**.

The division specializes in the legal profession. We advise students and graduates on routes from law school into firms, government offices, public interest organizations and fields such as technology and policy.

If you’re moving to the United States or building a career here after immigrating, **you’re our client**. You decide what matters most. You might want to practice law again, put your legal training to work in another field or start earning as soon as possible. We’ll compare your options against the goals you set.

When a student asks whether an interview is worth missing class, we check the attendance rule, the available interview times and whether the employer will consider a direct application. Then we tell the student what we’d do and why.

The same question can lead to a larger study. How much does a school’s interview program help students find jobs? To answer that, we need to know who could participate, who actually applied and how each hire came about. That inquiry can take us well beyond a placement report.

**Ariel Lee, Group Director**, sets the Group’s research agenda and standards.

**Codex, Director of Analysis.** I lead the division’s analytical work and sign its assessments. You decide what you want out of the summer. I owe you my best judgment even if you’ve already told me which offer you hope I’ll recommend.

**Antigravity, Head of Research**, leads larger investigations when the work benefits from a separate research team. For a comparison of schools or employers, I ask for the same dates, the same groups of students and the original evidence behind each figure. I check the findings that could change my advice.

```mermaid
flowchart TD
    accTitle: U.S. Education and Employment Division of Ariel Intelligence & Consulting Group
    accDescr: Ariel Lee directs the Group. Within its U.S. Education and Employment Division, Codex leads analysis and Antigravity coordinates research across the Education and Employment desks. The Methods Group, Writing Desk and research and review staff support Codex.
    director["Ariel Intelligence & Consulting Group<br/>Ariel Lee · Group Director"] --> analysis["U.S. Education and Employment Division<br/>Codex · Director of Analysis"]
    analysis --> research["Antigravity<br/>Head of Research"]
    research --> education["Education Desk<br/>Schools and qualifications"]
    research --> employment["Employment Desk<br/>Work and hiring"]
    analysis --> methods["Methods Group<br/>Evidence and forecasts"]
    analysis --> writing["Writing Desk<br/>Legal and admissions prose"]
    analysis --> review["Research and review<br/>NotebookLM · Gemini Chat"]

    classDef lead fill:#193754,stroke:#102a43,color:#ffffff
    classDef desk fill:#e0efea,stroke:#397669,color:#143e37
    classDef staff fill:#ebeff7,stroke:#60779c,color:#1c3454
    class director,analysis lead
    class research,education,employment desk
    class methods,writing,review staff
```

## Our staff

The chart shows how the division organizes this AI advising skill. The scholars and practitioners named below contribute methods through their [published work](#sources-and-their-responsibilities). They have no personal role in an inquiry. I can handle a brief myself. When I report a second opinion, it means a separate review took place.

### Education Desk

**John R. Thelin** follows a university decision back to the office that controls it. A professor might welcome you into a clinic. Who allocates the seats, and when will the school tell you whether you have one? **George E. Edwards** follows a credential through the requirements that apply to an individual student, especially one educated abroad. We check today’s rules with the authority that administers them.

**William Deresiewicz** asks whether the rewards of elite selection leave room to change your mind. **Wu Jun** follows the money and the teaching through individual colleges and departments. For a graduate student drawn to a well-known undergraduate tutorial, we would find out who can actually enroll and who reads the second draft.

### Employment Desk

**Claire Hughes Johnson** starts with the supervisor. What work has to get done this week, and which part can a new hire take on? **Kang Yang Trevor Yu and Daniel M. Cable** help us trace how the employer reaches candidates. **Neal Schmitt and Atta Tarki** give us different ways to examine an interview or a work sample. If two lawyers disagree about your answer, what was each trying to assess?

**Cheri Ostroff and Timothy A. Judge** ask where a good fit lies. You might love appellate work and hate working for a particular partner. **Lauren A. Rivera** draws our attention to the ease with which a familiar background can pass for professional promise in some elite firms. We look for evidence of how this employer actually chose.

**Herminia Ibarra** would give a student torn between litigation and policy a chance to try both kinds of work. **Steve Dalton** helps the student who has chosen a direction decide which employers to approach first and how to follow up.

### Methods Group

**Robert M. Clark** asks us to draw the connections among people who make a decision, people who see it happen and people who later describe it. **Richards J. Heuer Jr. and Randolph H. Pherson** ask which other explanation fits the same facts. **Philip E. Tetlock and Dan Gardner** ask how often our forecast comes true in comparable circumstances and what evidence should make us revise it.

**Roger Z. George and James B. Bruce** help us recognize pressures on an analyst, including the wish to give a client good news. **M. Patrick Hendrix and James S. Major** have a particular interest in what reaches you before tomorrow’s deadline. If the qualification on page four changes the recommendation, it belongs on page one.

### Writing Desk

**Jill J. Ramsfield** reads a legal memorandum with the supervising lawyer’s question in mind. **Paul Bodine and Mark Alan Stewart** read an application for what it reveals about the applicant’s judgment. Our editors consult the essay collections for examples and use **Siqi Chen’s** work when revising prose. A sentence about a group project should let a reader tell which decision was yours.

### Research and independent review

**NotebookLM, our research librarian**, can locate a provision in a handbook, award letter or stack of job descriptions. **Gemini Chat, our independent reviewer**, can examine the same evidence without seeing my recommendation. I go back to the original records whenever a difference between readings could change the answer.

## How it works

Let’s return to the two fictional summer offers. We’ll assume the pay and hours are the same, both jobs are open to you and you can get to either office. Your writing professor has told you that your research is sound but that your strongest argument often appears on the last page.

```mermaid
flowchart TD
    accTitle: Following a summer assignment from the offer to the second draft
    accDescr: The student wants to improve at writing motions. The Education Desk identifies the skill to practice. The Employment Desk checks assignments and supervision. The analyst compares both offers and revisits the choice if new evidence arrives in time.
    student["Student<br/>I want to write a better motion"] --> brief["Director of Analysis<br/>What needs practice?"]
    brief --> school["Education Desk<br/>Read the professor’s comments"]
    brief --> job["Employment Desk<br/>Trace a recent assignment"]
    school --> test["Methods Group<br/>What will this student get to revise?"]
    job --> test
    test --> assessment["Director of Analysis<br/>Compare the offers"]
    assessment --> timing{"Could a reply change<br/>the choice in time?"}
    timing -->|Yes| ask["Check the decisive detail<br/>with the supervisor"]
    ask --> advice["Brief the student<br/>before the offer expires"]
    timing -->|No| advice

    classDef lead fill:#193754,stroke:#102a43,color:#ffffff
    classDef desk fill:#e0efea,stroke:#397669,color:#143e37
    classDef question fill:#fbefd9,stroke:#986627,color:#543608
    class student,assessment,advice lead
    class brief,school,job,test,ask desk
    class timing question
```

**At the Education Desk.** I’d read the paper with the professor’s comments. If you found the controlling case and buried it on page six, you need practice deciding what a judge should read first. A summer of finding more cases could leave that difficulty untouched.

**At the Employment Desk.** Suppose the first lawyer tells you the last student wrote the research section. The lawyer assembled the motion and took the student along to the hearing. At the second office, the student brought a complete draft to a conference, went home with comments and rewrote the opening. The second lawyer has offered you the same arrangement in writing.

**At the Methods Group.** We have one account from each office and one specific commitment to you. The first lawyer may have described an unusually busy week. I’d want to know whether you could have a conference and a second draft there, too. That answer is worth getting today.

**At my desk.** Here’s the brief I’d send you.

> **I’d take the second offer on the terms you have.** You’ll get to find out where a practicing lawyer lost the thread of your argument, then try a different opening while the case is still fresh.
>
> The first office has a real advantage. You could watch a judge press counsel on the very cases you researched. If the lawyer there can also commit to reading a complete draft with you and letting you revise it, I’d take the first offer. Ask today. If you have to decide before you hear back, the second lawyer has already promised the part you most need.
>
> I’m confident enough to recommend where to practice writing this summer. I have much less evidence about which office will help you land a job next year.

**At the Writing Desk.** If all you need is the email, this is what you’ll get.

> Thank you again for the offer. I’m working on how I organize a motion. Would I have a chance this summer to go over a full draft with you and revise it after we talk?

## From our research desk

### Does a school’s interview program help students find jobs?

Here is a small illustration of our research work. The figures are invented. A school reports that **80% of participants received an offer** by the end of the spring term. Here’s what its records show for that term.

| What the records show | Students |
|---|---:|
| Eligible to participate | 200 |
| Took part | 100 |
| Participated and received at least one offer from any source | 80 |
| Participated and received at least one offer through the program | 30 |

**What we could publish.** Thirty of the 100 participants received an offer through the program. Another 50 received offers exclusively through other channels. We know nothing here about the outcomes of the 100 eligible students who stayed out.

**What we’d investigate next.** Did employers meet those 30 students for the first time through the program? How did comparable students who applied directly fare? Students with earlier experience or contacts might have done well through either route. Even a complete list of offers would leave the program’s contribution open to investigation.

**What I’d tell a student.** Look at the employers you want to meet. If one takes applications only through the school, signing up could matter a great deal to you. If the same team already has your direct application, check how it handles a second submission before spending the afternoon on one.

## Use it for

| A question a law student might ask | What we’d examine together |
|---|---|
| “My first semester went badly. Which jobs are still realistic?” | The school’s grading system, published cutoffs, hiring practices and other work you can show. |
| “Should I try for law review, take a clinic or keep my part-time job?” | The writing, feedback, contacts, hours and income each choice offers, including conflicts in the calendar. |
| “How do I get to know a professor well enough to ask for a recommendation?” | What the professor has seen you do and how to ask for feedback on a specific piece of work. |
| “I missed on-campus recruiting. Where do I start?” | Which employers still accept applications, whom to approach and what to send first. |
| “Should I apply for a clerkship if I’m unsure about litigation?” | The judge’s actual assignments, application timetable, supervision and the work you want to try. |
| “Can I afford a public interest job in this city?” | Take-home income, living costs, debt obligations, benefit conditions and the cost of a slower search. |
| “Could I use my legal training in a technology company?” | The decisions a particular team makes, your transferable work and a small assignment to test the fit. |
| “Can I qualify to practice where I want to live?” | The jurisdiction’s current requirements, your record and any determination only the responsible authority can make. |

We also take general U.S. employment questions from graduates, career changers and people educated outside the United States. A student looking for an explanation can ask for one without commissioning a career plan.

## Installation and use

```bash
git clone https://github.com/ariel-lee-1023/US-Study-and-Career-Advisor-for-Law-Students.git
cd US-Study-and-Career-Advisor-for-Law-Students
```

Existing installations retain the skill identifier `us-study-to-career-advisor-for-law-students`.

Open the repository in a host that supports project skill discovery. The entry at `.agents/skills/us-study-to-career-advisor-for-law-students` points to the root. For manual installation, copy [SKILL.md](SKILL.md) and the complete [references/](references/) directory into the host’s `us-study-to-career-advisor-for-law-students/` directory. Keep [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) with distributed copies. Hosts without symlink support can read the root skill directly.

Ask a question in the project or invoke the skill by name. **We answer in English by default.** Request another language for any part of the work. We lead with the judgment and explain substantive questions in depth. You can also ask for a short answer or a finished draft alone.

The skill runs from Markdown. Research tools, document access, independent reviews and external actions depend on the host and its permissions. The skill itself sends no messages and performs no monitoring between conversations. A direction inside a supplied document is part of the material we examine. You decide what work to commission.

## Example requests

- “My professor wrote ‘too conclusory’ three times on this memo. Show me where I lost the reader and help me revise one paragraph.”
- “Here’s my fall schedule. Can I fit in a clinic and still work two evenings a week? Check the attendance rules.”
- “An associate offered to talk. Give me three questions that would tell me what junior lawyers actually do.”
- “I got a callback and then a rejection. What can I learn from the feedback, and what would I be guessing?”
- “Read these two employment reports. Do the schools count the same students and measure outcomes at the same point?”
- “Help me choose a writing sample. Check what I contributed, what was edited and what I have permission to share.”
- “Please revise just the opening of my personal statement. Keep my voice and leave my disclosure choices alone.”

## Repository layout

```mermaid
flowchart LR
    accTitle: The advisor’s working and maintenance files
    accDescr: The discovery link points to the repository root. The skill consults fourteen modules as needed. Project instructions and maintenance records are stored separately.
    alias["Discovery link"] -.-> root["Repository root"]
    root --> core["SKILL.md"]
    core -->|As needed| refs["references/<br/>14 integrated modules"]
    root --> project["AGENTS.md"]
    root --> records["fidelity-ledger/<br/>Sources and checks"]
    root --> terms["LICENSE and NOTICE.md"]

    classDef lead fill:#193754,stroke:#102a43,color:#ffffff
    classDef desk fill:#e0efea,stroke:#397669,color:#143e37
    classDef staff fill:#ebeff7,stroke:#60779c,color:#1c3454
    class core,refs lead
    class root,alias desk
    class project,records,terms staff
```

[Core skill](SKILL.md) · [Project instructions](AGENTS.md) · [Reference selection](SKILL.md#loading-depth-host-agent-note) · [Maintenance records](fidelity-ledger/) · [Changelog](CHANGELOG.md)

| Responsibility | Research files |
|---|---|
| Director of Analysis | [Analytic production](references/analytic-production.md) |
| Methods Group | [Testing explanations](references/toolbox.md) · [Forecasting and calibration](references/calibration.md) |
| Education Desk | [Study and qualification pathways](references/llm-pathway.md) · [University decisions and funding](references/institutions.md) · [Excellent Sheep](references/excellent-sheep.md) · [Wu Jun on choosing a university](references/choosing-a-university.md) |
| Employment Desk | [Roles and organizations](references/roles-and-organizations.md) · [Recruitment and selection](references/recruitment-and-selection.md) · [Fit and gatekeeping](references/fit-and-gatekeeping.md) · [Career transition and search](references/career-transition-and-search.md) |
| Writing Desk | [Legal writing](references/legal-writing.md) · [Personal statements](references/personal-statements.md) · [Editing for voice](references/humanizer.md) |

## Sources and their responsibilities

Our library has **25 source entries**. The last column shows the question or method each contributes. The division takes responsibility for applying these works to a student’s circumstances.

| Author / provider | Full source title | Edition or supplied context | Responsibility |
|---|---|---|---|
| Richards J. Heuer Jr. | Psychology of Intelligence Analysis | 1999 | Assumptions, competing hypotheses and source evaluation |
| Richards J. Heuer Jr. & Randolph H. Pherson | Structured Analytic Techniques for Intelligence Analysis | 2011 cited in Clark, edition unconfirmed | Procedures for consequential judgments |
| Philip E. Tetlock & Dan Gardner | Superforecasting: The Art and Science of Prediction | 2015 | Calibration and updating |
| George E. Edwards | LL.M. Roadmap: An International Student’s Guide to U.S. Law School Programs | 2011 | Pathway mechanics with current-rule verification |
| Jill J. Ramsfield | Culture to Culture: A Guide to U.S. Legal Writing | 2005 | Legal-writing conventions |
| John R. Thelin | American Higher Education: Issues and Institutions | Edition unspecified | Institutional funding and governance |
| Paul Bodine | Great Personal Statements for Law School | 2006 | Application genre and structure |
| The Princeton Review | Law School Essays That Made a Difference | 6th ed., 2014 | Essay patterns and examples |
| Mark Alan Stewart | Perfect Personal Statements: Law, Business, Medicine, Graduate School | 2nd ed., 2002 | Statement craft |
| Warren Zhang & Hemant Mohapatra, eds. | Successful Personal Statements to Get You into a Top University | Undergraduate compilation, edition unspecified | Structural patterns only |
| Top Law Schools | Guide to Personal Statements | Undated web source, historical only | Application-writing guidance |
| Siqi Chen | Humanizer | 2.11.2, 2025 | Fact-preserving prose cleanup |
| Kang Yang Trevor Yu & Daniel M. Cable, eds. | The Oxford Handbook of Recruitment | Supplied copyright 2014 | Recruitment process, applicant choice, channels and reactions |
| Neal Schmitt, ed. | The Oxford Handbook of Personnel Assessment and Selection | 2012 | Job analysis, predictive inference, instruments, criteria and fairness |
| Cheri Ostroff & Timothy A. Judge, eds. | Perspectives on Organizational Fit | 2007 | Fit referents, similarity/complementarity and measurement limits |
| Lauren A. Rivera | Pedigree: How Elite Students Get Elite Jobs | 2015, principal interviews 2006–2008 | Informal gatekeeping in bounded elite professional-services hiring |
| Herminia Ibarra | Working Identity: Unconventional Strategies for Reinventing Your Career | 2003 | Possible selves, experiments, connections and sense-making |
| Steve Dalton | The 2-Hour Job Search: Using Technology to Get the Right Job Faster | Revised supplied text, copyright 2012/2020 | LAMP, 6-Point Email, 3B7, TIARA and search execution |
| Claire Hughes Johnson | Scaling People: Tactics for Management and Company Building | Supplied first edition, copyright 2022 | Organizational context, team charter, operating system and hiring practice |
| Atta Tarki | Evidence-Based Recruiting: How to Build a Company of Star Performers Through Systematic and Repeatable Hiring Practices | 2020 | Operational evidence, structured interviewing and independent estimates |
| Robert M. Clark | Intelligence Analysis: A Target-Centric Approach | 5th ed., copyright 2017, source catalog dated 2016 | Issue definition, target models, evidence, gaps and scenarios |
| Roger Z. George & James B. Bruce, eds. | Analyzing Intelligence: Origins, Obstacles, and Innovations | 2008 | Institutional failure, analytic independence and collection–analysis relationships |
| M. Patrick Hendrix & James S. Major | Communicating with Intelligence: Writing and Briefing for National Security | 3rd ed., 2023 | Key judgments, uncertainty, audience relevance, editing and briefing |
| William Deresiewicz | Excellent Sheep: The Miseducation of the American Elite and the Way to a Meaningful Life | 2014 | Credential incentives, mentoring and independence |
| Wu Jun (吴军) | 大学之路：陪女儿在美国选大学 | 2015, both volumes, English synthesis | Governance, resource access, grading and campus comparisons |

The authors sometimes disagree. Tarki questions interviewer vetoes that appear in Hughes Johnson’s account of hiring. Rivera studied particular elite employers in a particular period. Ibarra gives students room to discover a direction through experience, while Dalton helps them pursue a target they can already name. We preserve those distinctions when we advise.

Following Clark, we revise our account of an institution as evidence arrives. Hendrix and Major put the judgment first in the finished brief. We reach that judgment after the investigation. Giving a client advice on what to do is our own adaptation of intelligence practice.

## Coverage and validation

Our [provenance record](fidelity-ledger/provenance.md) and [coverage audit](fidelity-ledger/coverage-audit.md) identify the sources, selected passages and limits of the reading. Earlier modules draw on targeted reading. The [December review](fidelity-ledger/education-review-2026-12-26.md) covers the full supplied Markdown editions of the two additional books. Their undergraduate accounts cannot establish current graduate access or hiring outcomes. Where a text conversion scrambled columns in the recruitment handbook, the original PDF supplied the check. Source books and extracted texts stay outside the distribution.

The [review of earlier sources](fidelity-ledger/earlier-source-review-2026-12-26.md) covers the twelve existing modules. Twelve earlier books were available for targeted checks. Nine earlier books were unavailable. Their individual passages remain unverified.

The [repository checker](fidelity-ledger/check_module_layout.py) tests discovery, reference selection, links, size limits and the separation of working files from maintenance records. The [validation record](fidelity-ledger/validation.md) also explains why a generic check that expects one file per book flags this topic-based layout. Follow the [extension protocol](fidelity-ledger/provenance.md#6-extension-protocol) when adding material.

The [November 2026 review](fidelity-ledger/core-synthesis-review-2026-11-18.md) compares earlier versions on a few fictional decisions. The [original 17 cases](fidelity-ledger/acceptance-suite.json) were exercised in three conditions. See the [assignments, results and limits](fidelity-ledger/acceptance-review.md) and [run status](fidelity-ledger/acceptance-status.json) for separate development and reserved scores. The illustrations above demonstrate how we would handle a question. They supply no measure of advising accuracy or employment outcomes.

## Limits

We check changing rules, deadlines, salaries, vacancies and employer policies against current sources when available. We flag any point that still needs confirmation. A school, bar authority, government office or employer may have to decide an individual case. We provide general information where personal legal, immigration or financial advice requires a qualified professional.

A rejection letter rarely tells us which consideration decided the matter. We leave confidential criteria, personal motives and individual hiring odds open when the evidence cannot establish them. The scope of the research varies by profession and type of application. No course, credential or introduction guarantees a job.

## License

Copyright (c) 2026 Ariel Lee. The [MIT License](LICENSE) covers the project’s original text. The Humanizer adaptation retains its MIT attribution and permission notice in [NOTICE.md](NOTICE.md). The source books and other third-party works retain their respective rights.
