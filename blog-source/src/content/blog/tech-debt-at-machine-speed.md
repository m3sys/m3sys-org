---
title: "Tech Debt at Machine Speed"
subtitle: "The LLM wrote it fast. Now who maintains it?"
date: 2026-11-23
description: "LLMs produce plausible code faster than anyone can review it, so tech debt now accumulates at generation speed. Here's what that debt looks like, why it happens, and the guardrails that keep a codebase clean."
tags: [llm, tech-debt, engineering, agents]
thumbnail: "thumbs/tech-debt.svg"
slug: tech-debt-at-machine-speed
---

An LLM helped me build a working data pipeline in days. Not a demo — a real one. Scrapers that pull full property records from the county appraiser, an enrichment pass, foreclosure filings joined in on Parcel ID, exports at the end. It works. I sell data out of it.

It's also a mess. No separation of concerns. The same logic copied across scrapers with small variations, because writing it again was faster than finding the shared version. Fetching, parsing, cleaning, and storing tangled together in the same files. I knew it while it was happening, and I shipped it anyway — because it worked, and working was the deadline. Now I'm cleaning it up, and the cleanup is teaching me more than the build did.



## The new shape of tech debt

Tech debt used to accumulate at typing speed. You took a shortcut, you knew you'd taken it, and the interest came due slowly. LLM-generated code changes the rate, not the nature. A model produces plausible code faster than any human can review it, so debt now accumulates at generation speed.

It has a recognizable shape. Copy-paste variants instead of shared code — five near-identical functions where one parameterized function belongs. God files that do everything because each session added “just one more thing” to the file that was open. Silent shortcuts: error handling that swallows the error, a hardcoded value where a config belongs. Dependency sprawl, because adding a package is one sentence in a prompt. And the deepest problem: code that no one fully holds in their head — not you, because you didn't write most of it line by line, and not the model, because next session it starts from zero.



## Why it happens

None of this is the model being lazy. It's the model doing exactly what it's set up to do. It optimizes for “works now” — the task in front of it, passing the test in front of it. It has no memory of your architecture between sessions unless you give it one. And its reward is completing the request, not the state of your codebase in a year. A human junior developer learns your codebase by living in it. The model visits, produces, and forgets. If nobody supplies the long view, every visit optimizes locally and the whole quietly rots.



## Ways around it

**Rules the agent always sees.** The cheapest fix I found is a short `AGENTS.md` the agent reads every session, carrying a minimalism ladder: if it isn't needed, skip it; if it exists in the codebase, reuse it; standard library before dependencies; native platform features before frameworks; one line before fifty; and only then, the minimum code that works. It's the Ponytail approach — an insistence on less code, stated once, applied every session. The model can't remember your standards. A file can.

**Deterministic enforcement instead of vibes.** Rules in a document are advice. Rules as executable checks are law. Architecture boundaries can be enforced with dependency-cruiser: forbid layer violations and circular dependencies, and the build fails when a scraper reaches into a layer it shouldn't touch. Knip finds dead code and unused exports, which matters most right before a refactor — there's no point cleaning code nothing calls. These tools don't care how the code was written or by whom. That's the point.

**Spec before code.** A short spec — inputs, outputs, boundaries, what “done” is tested against — written before generation starts, gives the model the architecture it can't remember. Small modules with clean boundaries follow from it: a module you can describe in one sentence is a module a future session can safely modify.

**Tests from saved fixtures.** My pipelines store raw captures before parsing, which turned out to be the best testing decision I never planned. Saved real responses are fixtures for free: rewrite the parser, run it against last month's captures, and diff the output. If the rewrite is right, the data matches. That turns “refactor and pray” into “refactor and prove it.”

**Periodic audit passes.** Before touching a messy codebase, rank the mess. Which duplication costs the most, which god file blocks the most changes, what's actually dead? An audit pass that produces a ranked list — and stops there — keeps cleanup deliberate instead of a wandering rewrite that breaks working code.

**Design so parts are replaceable.** Store raw data first, and parsers become disposable: when a site changes, rewrite the parser against the stored captures and lose nothing. Keep scrapers, enrichment, and export as separate stages with files or queues between them, and any one stage can be rebuilt without touching the others. Replaceability is what converts debt from a crisis into maintenance.



## The fix isn't a better model

A better model will write better first drafts. It will still forget your architecture between sessions, still optimize for the task in front of it, still produce code faster than you can review it. The fix is engineering discipline around the model: guardrails as code, not hope. Standards in a file it always reads, checks that fail the build, tests built from real data, and a design where the messy parts can be thrown away safely.

That's the problem I'm now building my scraping platform to solve directly: generate the scraper once, with the structure baked in — raw capture, parse, validate, store, as separate stages every time — and when the site breaks, repair the one stage that broke instead of regenerating chaos. The speed was never the problem. Speed without structure is. And structure, it turns out, is still my job.

*Code and projects: [github.com/m3sys](https://github.com/m3sys) · The pipeline this post is about powers the [Southwest Florida enriched dataset](https://m3sys.org/products/).*
