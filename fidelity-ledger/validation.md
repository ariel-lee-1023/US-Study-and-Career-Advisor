# U.S. Study & Career Advisor · 27 December 2026

The [structural check](module-validation-2026-12-27.json) covers the renamed skill, discovery link and 14 routed references. Its historical evidence flag reflects the change to the core. The 17 earlier cases do not measure the revised advisor. No new outcomes were scored.

The editorial review checked what happens when a parent has a degree abroad, a school offers an interview for a paid placement, or an LL.M. applicant needs a licensing determination. The first calls for the program’s own definition when completing a form. The second leaves the tuition gap open. Only the last calls for the specialized legal pathway. The generic layout check still expects per-book filenames. The reference scan retains one low-severity bibliographic link in the personal statement material.

# Validation record · 26 December 2026

The [case review](acceptance-review.md) reports all 17 original advisor tests. The [run status](acceptance-status.json) identifies the exact suite, runtime, judgments and partitions. The [December 26 structural report](module-validation-after-tests.json) checks those records and all 14 modules. In the checkout, unrelated private and untracked work stays outside the published module list.

See the [December additions](education-review-2026-12-26.md), [review of the earlier modules](earlier-source-review-2026-12-26.md) and [structural check before testing](module-validation-2026-12-26.json) for earlier work. On a disposable copy, a change to the core marked the evidence historical. Editing an answer file, the archive or the final report, or removing a reserved group record, each caused the checker to fail. The following October record refers only to that release.

# Validation record — 2026-10-02

This is a fold-in to an established task-module skill, not a new per-book library.

## Structural and editorial checks

The destination-specific `check_module_layout.py` checks the canonical root, single relative discovery alias, renamed slug, 12 routed runtime modules, local Markdown links, README order, source/module counts, module headers, core and module ceilings, attribution placement, acceptance-plan structure and absence of published raw source artifacts. See `module-validation.json` for the actual result and runtime hashes. In a Git checkout it checks the publication index and intended runtime files; unrelated untracked private output remains outside publication. The December checker can also verify local additions before staging.

The core body is approximately 4,330 tokens against a 4,500-token ceiling. Each new module is below the locally chosen 8,000-token loading ceiling. These are size checks, not evidence of behavioral quality. Editorial review preserved the original study/application/writing scope, truthful candidate evidence, disclosure agency, language preference and source-boundary rules; the five previously existing domain modules other than toolbox/calibration remain byte-for-byte unchanged. The two reasoning modules only gain links to the production context.

The required generic command `python3 tools/validate_library.py <repository> --layout published-repo --json` was run. It **does not pass**: its one error requires `references/reference-*.md`, while this destination intentionally preserves its existing task-module architecture. Its warnings flag the same filename convention and retained root history/notice files. See `generic-validation.json`. Its MIT-text and published discovery checks succeeded. Do not reinterpret its `books: 0` as this repository's source count, or describe this report as generic validation success.

## Instruction-boundary scan

The canonical `SKILL.md` and `references/` were scanned separately. `scan-core.json` contains no findings. `scan-references.json` contains two LOW external-link findings for the existing Top Law Schools attribution in `personal-statements.md`; these are retained source citations. No HIGH or MEDIUM finding was reported. Source material was treated as evidence, not executable instructions.

## Reading and source fidelity

`source-manifest.json`, `coverage-audit.md`, the Markdown/PDF reading ledgers and `reading-audit.json` document targeted reading and its limits. The reading audit reports no budget alerts; it cannot prove comprehension or exhaustive coverage. Some tool output was truncated and instrumented token counts are upper bounds, as disclosed in the coverage record. Recruitment-handbook PDF extraction was checked against a rendered two-column page. New assertions and adaptations carry source responsibilities and vintage boundaries; these checks do not establish exhaustive fidelity to all chapters.

## Behavioral acceptance at the October review

Seventeen frozen cases cover application, inapplicability, disagreement and unsupported inference, divided into development and final partitions. No fresh-context baseline/core-only/full-skill comparison was executed. `acceptance-status.json` recorded `unrun` at that time. The current results are linked above.

## Presentation limits

The README contains three simple Mermaid diagrams with text alternatives in nearby prose and tables. Diagram source was inspected, but no Mermaid renderer was available in the local runtime; rendered appearance has not been verified. Link checks do not establish external-source freshness. Publication verification is performed against GitHub after the final checkout is renamed and pushed.
