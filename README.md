# First in the Family · U.S. Study & Career Advisor

I help students who are **the first in their families to study in the U.S.** choose a program, find their way around campus and get a start in a career. Maybe your parents earned degrees in another country. Maybe you’re the first in the family to go to college anywhere. Bring the question nobody at home has had to answer before.

Imagine you and your family are at the kitchen table with two offers for a master’s in data analytics. After grants, one program costs $8,000 more. Your dad has circled three words in the brochure.

*Paid summer internships.*

“Would that cover the difference?”

I’d turn to your offer letter. **Does it give you a job, or a chance to apply for one?** And when would you actually get paid?

I’m Codex, Director of Analysis for the U.S. Education and Employment Division. Let me show you what I’d try to find out before Friday’s deposit deadline.

[Our division](#our-division) · [Our staff](#our-staff) · [The two offers](#how-it-works) · [Research notes](#from-our-research-desk) · [Student questions](#use-it-for) · [Installation](#installation-and-use) · [Examples](#example-requests) · [Files](#repository-layout) · [Sources](#sources-and-their-responsibilities) · [Validation](#coverage-and-validation)

## Our division

**Ariel Intelligence & Consulting Group** is an AI think tank that combines research, intelligence analysis and consulting. This advisor is part of the Group’s **U.S. Education and Employment Division**.

We advise students and graduates across fields, from the first application through a change of career. Ask how to approach a professor about a research opening, compare two financial aid letters or decide whether to accept your first job. We have particular resources for legal education and practice. We keep their rules specific to those programs and professions.

If you’re moving to the United States or building a career here after immigrating, **you’re our client**. You might want to start earning soon, qualify in a profession you practiced elsewhere or try a different line of work. You decide which matters most. We can help you explain the tradeoffs to your family, too.

When a student asks whether an interview is worth missing class, we check the attendance rule, the available interview times and whether the employer will consider a direct application. Then we tell the student what we’d do and why.

The same question can lead to a larger study. How much does a school’s interview program help students find jobs? To answer that, we need to know who could participate, who actually applied and how each hire came about. That inquiry can take us well beyond a placement report.

**Ariel Lee, Group Director**, sets the Group’s research agenda and standards.

**Codex, Director of Analysis.** I lead the division’s analytical work and sign its assessments. I owe you my best judgment even if you’ve already told me which offer you hope I’ll recommend.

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
    analysis --> writing["Writing Desk<br/>Applications and professional writing"]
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

**Cheri Ostroff and Timothy A. Judge** ask where a good fit lies. You might love designing experiments and hate the way a particular lab runs. **Lauren A. Rivera** draws our attention to the ease with which a familiar background can pass for professional promise in some elite firms. We look for evidence of how this employer actually chose.

**Herminia Ibarra** gives us a way to explore a choice between research and teaching by trying a piece of each job. **Steve Dalton** helps the student who has chosen a direction decide which employers to approach first and how to follow up.

### Methods Group

**Robert M. Clark** asks us to draw the connections among people who make a decision, people who see it happen and people who later describe it. **Richards J. Heuer Jr. and Randolph H. Pherson** ask which other explanation fits the same facts. **Philip E. Tetlock and Dan Gardner** ask how often our forecast comes true in comparable circumstances and what evidence should make us revise it.

**Roger Z. George and James B. Bruce** help us recognize pressures on an analyst, including the wish to give a client good news. **M. Patrick Hendrix and James S. Major** have a particular interest in what reaches you before tomorrow’s deadline. If the qualification on page four changes the recommendation, it belongs on page one.

### Writing Desk

**Jill J. Ramsfield** reads a legal memorandum with the supervising lawyer’s question in mind. **Paul Bodine and Mark Alan Stewart** read an application for what it reveals about the applicant’s judgment. Our editors consult the essay collections for examples and use **Siqi Chen’s** work when revising prose. A sentence about a group project should let a reader tell which decision was yours.

### Research and independent review

**NotebookLM, our research librarian**, can locate a provision in a handbook, award letter or stack of job descriptions. **Gemini Chat, our independent reviewer**, can examine the same evidence without seeing my recommendation. I go back to the original records whenever a difference between readings could change the answer.

## How it works

Let’s return to those two fictional offers. Both courses would prepare you for the kind of work you want. You can afford the less expensive program. At the other one, you would need the internship to cover the extra $8,000 on the fall bill.

```mermaid
flowchart TD
    accTitle: Can summer earnings cover the extra tuition?
    accDescr: Check the award, placement terms and pay dates against the fall bill. Reconsider the more expensive offer if the funding is secure in time.
    student["Two offers<br/>$8,000 difference"] --> brief["Read the offer letter"]
    brief --> school["Which students qualify?"]
    brief --> job["Who selects and pays interns?"]
    school --> test["What is promised to this student?"]
    job --> test
    test --> assessment["Compare net pay and pay dates<br/>with the tuition bill"]
    assessment --> timing{"Is the gap covered in time?"}
    timing -->|Yes| ask["Compare supervision and projects"]
    timing -->|No| advice["Choose the affordable program<br/>unless new funding arrives"]

    classDef lead fill:#193754,stroke:#102a43,color:#ffffff
    classDef desk fill:#e0efea,stroke:#397669,color:#143e37
    classDef question fill:#fbefd9,stroke:#986627,color:#543608
    class student,assessment,advice lead
    class brief,school,job,test,ask desk
    class timing question
```

Suppose your letter promises an interview. The program director tells us that most students found placements last year. When we ask about your one-year track, though, the director sends a report covering both tracks together. It tells us very little about the odds for students who have only one summer.

There’s a second problem. Even a job that pays $8,000 over the summer could leave you short. How much would you keep after the extra cost of getting to work or living in another city? Put the pay dates next to the date the school needs the money.

**Here’s what I’d tell you and your family.**

> I’d take the less expensive offer on Friday if the only commitment you have is an interview. The other program may have excellent employers. You would still be committing to pay the extra tuition before you knew whether any of them would hire you.
>
> If the school offers you a funded placement in writing and the pay covers the gap in time, I’d look again. Then I’d want to know which supervisor would let you take an analysis all the way from the raw data to a decision someone actually makes.

**If you just need the email**, I’d send something this short.

> Thank you for the offer. I’m deciding by Friday and need to understand how the paid internships work for students in the one-year track. Does my offer include a placement, or would I apply separately? If it includes one, could you confirm the pay and the first pay date?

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

| A question you might bring | What we’d examine together |
|---|---|
| “My first semester went badly. Which jobs are still realistic?” | The school’s grading system, published cutoffs, hiring practices and other work you can show. |
| “My scholarship renews if I stay in good standing. What does that mean here?” | The terms in the award letter, the academic policy it relies on and who decides about renewal. |
| “How do I get to know a professor well enough to ask for a recommendation?” | What the professor has seen you do and how to ask for feedback on a specific piece of work. |
| “I missed on-campus recruiting. Where do I start?” | Which employers still accept applications, whom to approach and what to send first. |
| “My program advertises research from day one. Can I count on a lab place?” | Which students can apply, how the lab selects them and what a new student actually gets to do. |
| “Can I afford my first job in this city?” | Take-home pay, rent, deposits, transport and how long your savings must last before the first paycheck. |
| “Could I use my legal training in a technology company?” | The decisions a particular team makes, your transferable work and a small assignment to test the fit. |
| “Can I qualify to practice where I want to live?” | The jurisdiction’s current requirements, your record and any determination only the responsible authority can make. |

We also take general U.S. employment questions from graduates, career changers and people educated outside the United States. A student looking for an explanation can ask for one without commissioning a career plan.

## Installation and use

```bash
git clone https://github.com/ariel-lee-1023/First-in-the-Family-US-Study-and-Career-Advisor.git
cd First-in-the-Family-US-Study-and-Career-Advisor
```

The skill identifier is `first-in-the-family-us-study-and-career-advisor`. If you installed an earlier version manually, update the folder name and any saved shortcut to match.

Open the repository in a host that supports project skill discovery. The entry at `.agents/skills/first-in-the-family-us-study-and-career-advisor` points to the root. For manual installation, copy [SKILL.md](SKILL.md) and the complete [references/](references/) directory into the host’s `first-in-the-family-us-study-and-career-advisor/` directory. Keep [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) with distributed copies. Hosts without symlink support can read the root skill directly.

Ask a question in the project or invoke the skill by name. **We answer in English by default.** Request another language for any part of the work. We lead with the judgment and explain substantive questions in depth. You can also ask for a short answer or a finished draft alone.

The skill runs from Markdown. Research tools, document access, independent reviews and external actions depend on the host and its permissions. The skill itself sends no messages and performs no monitoring between conversations. A direction inside a supplied document is part of the material we examine. You decide what work to commission.

## Example requests

- “My parents both went to college overseas. I’m the first to study in the U.S. Help me explain the renewal conditions in these two aid letters to them.”
- “My professor invited me to office hours. I have a half-finished design and one question about it. How should I start?”
- “The internship listing says ‘preferred.’ Do I have enough evidence in my portfolio to apply?”
- “I’m choosing between two litigation internships. Both promise drafting. How can I tell who will read my work and let me revise it?”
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
| Education Desk | [LL.M. pathways](references/llm-pathway.md) · [University decisions and funding](references/institutions.md) · [Excellent Sheep](references/excellent-sheep.md) · [Wu Jun on choosing a university](references/choosing-a-university.md) |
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

The [November 2026 review](fidelity-ledger/core-synthesis-review-2026-11-18.md) compares earlier versions on a few fictional decisions. The [original 17 cases](fidelity-ledger/acceptance-suite.json) were exercised in three conditions on the earlier version. Those scores do not evaluate this revision or its broader audience. See the [assignments, results and limits](fidelity-ledger/acceptance-review.md) and [run status](fidelity-ledger/acceptance-status.json) for separate development and reserved scores. The illustrations above demonstrate how we would handle a question. They supply no measure of advising accuracy or employment outcomes.

## Limits

We check changing rules, deadlines, salaries, vacancies and employer policies against current sources when available. We flag any point that still needs confirmation. A school, bar authority, government office or employer may have to decide an individual case. We provide general information where personal legal, immigration or financial advice requires a qualified professional.

A rejection letter rarely tells us which consideration decided the matter. We leave confidential criteria, personal motives and individual hiring odds open when the evidence cannot establish them. The scope of the research varies by profession and type of application. No course, credential or introduction guarantees a job.

## License

Copyright (c) 2026 Ariel Lee. The [MIT License](LICENSE) covers the project’s original text. The Humanizer adaptation retains its MIT attribution and permission notice in [NOTICE.md](NOTICE.md). The source books and other third-party works retain their respective rights.
