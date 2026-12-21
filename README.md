# PromptWicket

A library of 50 standalone AI prompts with worked examples and quality checks. Choose a task in coding, web design, research, data analysis, writing, learning, product decisions, creative work or AI evaluation. Copy one block into your preferred assistant and replace the bracketed brief. No installation required.

**Quick picks** · [Build five portfolios](prompts/web-design/portfolio-lab.md) · [Fix a stubborn bug](prompts/software-engineering/debug.md) · [Research a decision](prompts/research/deep-research.md) · [Practice an interview](prompts/learning/interview.md)

[Download the latest release](https://github.com/NotKaede-11/PromptWicket/releases/latest) · [Try four real-world cases](CASES.md) · [Browse the catalog](catalog.json)

## Use a prompt

1. Choose the outcome you need below. Open the category for a description of what each prompt delivers.
2. Copy the block under **Copy this prompt** into your preferred assistant. Replace the bracketed fields with your own material. Specify any limits on tools, time, file edits or external actions.
3. Compare the answer to the example below the block. For recommendations, check the underlying evidence. For code, run the relevant tests in an appropriate environment.

For instance, start [a redesign](prompts/web-design/redesign.md) with this brief.

> Our community garden needs volunteers. On phones the first shift is buried under a long introduction. Keep the existing URLs, photos and signup form. Use these screenshots and the attached HTML. I can only change HTML and CSS. Show me the revised files and how to verify the signup path.

Use redacted material. Leave out credentials, private records and content you cannot share. An assistant with limited tools can draft work or explain how to verify it. A proposed test still needs a result.

## Where the checks come from

Each page ends with **Why this check matters** and a source you can open. The source gives the underlying example or practice. The task instructions and exercises are our own applications of it. You can use the prompt offline without opening the source.

Try the [four review exercises](CASES.md) if you want to see what an apparently good answer can miss. One asks whether two different survey percentages describe a change over time or a change in the question.

## What makes an answer worth keeping?

- [Debugging](prompts/software-engineering/debug.md) asks what observation would rule out the leading explanation before applying a fix.
- [Conflicting sources](prompts/research/conflict.md) tests whether two different adoption rates can both be true by reconstructing the populations each one counted.
- [Budget spreadsheet](prompts/data/spreadsheet.md) checks that moving a commitment to paid expenses leaves the available balance unchanged.
- [Oral defense](prompts/learning/defense.md) asks a question and waits. The follow-up depends on what you actually said.

## Browse by outcome

| Category | Count | Open a prompt |
| --- | ---: | --- |
| [Web design and interaction](prompts/web-design/README.md) | 8 | [Build five distinct portfolios](prompts/web-design/portfolio-lab.md) · [Research a visual direction](prompts/web-design/design-research.md) · [Rescue an existing website](prompts/web-design/redesign.md) · [Direct an interaction sequence](prompts/web-design/motion.md) · [Trace an accessible journey](prompts/web-design/accessibility.md) · [Critique a rendered interface](prompts/web-design/visual-review.md) · [Extract a design system](prompts/web-design/design-system.md) · [Design a dashboard for action](prompts/web-design/dashboard.md) |
| [Software engineering](prompts/software-engineering/README.md) | 10 | [Build the first working feature](prompts/software-engineering/vertical-slice.md) · [Understand an unfamiliar codebase](prompts/software-engineering/onboarding.md) · [Diagnose a stubborn defect](prompts/software-engineering/debug.md) · [Migrate a shared contract](prompts/software-engineering/migration.md) · [Refactor without changing behavior](prompts/software-engineering/refactor.md) · [Find a real performance bottleneck](prompts/software-engineering/performance.md) · [Review a proposed change](prompts/software-engineering/code-review.md) · [Design tests that catch regressions](prompts/software-engineering/test-plan.md) · [Review application trust boundaries](prompts/software-engineering/security.md) · [Prepare a release decision](prompts/software-engineering/release.md) |
| [Research and evidence](prompts/research/README.md) | 5 | [Investigate a consequential question](prompts/research/deep-research.md) · [Map a research field](prompts/research/literature.md) · [Read a difficult paper](prompts/research/paper.md) · [Resolve conflicting sources](prompts/research/conflict.md) · [Reproduce a published result](prompts/research/reproduce.md) |
| [Data and experiments](prompts/data/README.md) | 5 | [Audit a dataset before modeling](prompts/data/dataset.md) · [Plan a fair comparison](prompts/data/experiment.md) · [Explain data visually](prompts/data/chart.md) · [Evaluate a predictive model](prompts/data/model.md) · [Build an auditable spreadsheet](prompts/data/spreadsheet.md) |
| [Writing and documentation](prompts/writing/README.md) | 4 | [Edit without losing my voice](prompts/writing/voice.md) · [Write a decision memo](prompts/writing/brief.md) · [Write documentation someone can follow](prompts/writing/docs.md) · [Build a credible project case study](prompts/writing/career.md) |
| [Learning and interviews](prompts/learning/README.md) | 5 | [Teach a difficult concept](prompts/learning/teach.md) · [Build a study plan that adapts](prompts/learning/study.md) · [Rehearse an oral defense](prompts/learning/defense.md) · [Turn an idea into a feasible study](prompts/learning/proposal.md) · [Practice a role-specific interview](prompts/learning/interview.md) |
| [Product decisions and operations](prompts/product/README.md) | 7 | [Test a product idea before building](prompts/product/discovery.md) · [Cut a product down to a useful first release](prompts/product/scope.md) · [Choose between competing products](prompts/product/compare.md) · [Run a blameless project retrospective](prompts/product/retro.md) · [Automate a repeated process safely](prompts/product/automation.md) · [Resume interrupted work](prompts/product/resume-work.md) · [Prepare a reliable project handoff](prompts/product/handoff.md) |
| [Creative production](prompts/creative/README.md) | 4 | [Develop an original brand identity](prompts/creative/identity.md) · [Build a presentation around a decision](prompts/creative/slides.md) · [Storyboard an original short animation](prompts/creative/storyboard.md) · [Prototype a distinctive playable loop](prompts/creative/game.md) |
| [AI prompts and evaluation](prompts/ai-workflows/README.md) | 2 | [Improve a prompt against its actual goal](prompts/ai-workflows/prompt.md) · [Evaluate an AI workflow fairly](prompts/ai-workflows/evaluation.md) |

## Choose the right pace

- **Task** prompts aim for a usable result with checks suited to the available evidence. Include any time limit or required format in the brief.
- **Interactive** prompts for tutoring, defense and interview practice wait for your answer. Reply naturally to continue.
- **Multi-stage** work can span sessions. The portfolio lab starts with five runnable designs. Each gets two rounds of revision, a content audit and a side-by-side comparison with the existing site. Save the checkpoint before switching sessions.

You can use these with any assistant or your own skills. [SkillWicket](https://github.com/NotKaede-11/SkillWicket) is an optional companion for reusable development and design workflows. No installation or account with a specific service is required to read or copy a prompt.

## For agents and maintainers

[Browse the catalog](catalog.json) by ID, category, inputs, mode and deliverable. Each entry includes a short `check` from the prompt and a `source` with a label and URL. The CLI prints only the copyable instructions. [Agent instructions](AGENTS.md) explain how to select one prompt without loading the whole library. If you have a local copy and Python 3.10+, run `python -B choose.py debug` to print just the prompt. Run `python -B choose.py` to list IDs.

**Older links** used `prompts/<id>.md`. Look up that ID in the catalog to find its category path. The `resume` ID opens [Resume interrupted work](prompts/product/resume-work.md).

Edit the Markdown first. Keep one version per task, use a fictional example and include a failure the reader could plausibly miss. Update both indexes and the catalog. Run `python -B validate.py` and `python -B -m unittest discover -s tests`.

The prompts have been reviewed as written instructions. Offline tests cover structure, local links, source consistency, exact prompt selection and common accidental disclosures. They cannot detect future changes to external pages. We have no cross-model performance benchmark. [License](LICENSE)
