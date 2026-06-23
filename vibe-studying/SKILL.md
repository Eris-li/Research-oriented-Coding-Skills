---
name: vibe-studying
description: Use when the user wants chapter-by-chapter study notes from local course materials, especially slide-first exam preparation with Markdown notes, mathematical derivations, concept explanations, figures, and homework PDF problems with detailed solutions. Trigger for requests to learn a course from slides, exam summaries, textbooks, assignments, or to iteratively refine study notes in-place.
---

# Vibe Studying

## Overview

Use this skill to run a disciplined, source-grounded study-note workflow. Produce one Markdown note file per chapter or user-selected section, prioritize the user's course slides and exam summary, and fold homework problems with detailed solutions into the same chapter note.

## Source Priority

Read local project instructions first, such as `AGENTS.md`, `CLAUDE.md`, or user-provided workflow notes.

Use sources in this order unless the user says otherwise:

1. Exam summary or syllabus: determine the scope and likely test points.
2. Slides or lecture notes: use as the main explanation source.
3. Homework PDFs: extract relevant problems and write full solutions in the chapter note.
4. Textbook PDFs: use as auxiliary support, especially if scanned or hard to extract.
5. Your own domain knowledge: use only to connect derivations, fill small gaps, or explain standard results.

If slides and textbook disagree, prefer slides for the course-facing version and note the discrepancy briefly.

## Workflow

1. Identify the requested chapter, section, or concept. Only work on that scope.
2. Inspect the course material directory and locate matching slides, exam summary pages, textbook references, and homework PDFs.
3. If this is a new chapter, create one Markdown file in the notes directory. If the chapter already exists, edit it in place.
4. Write the requested section with derivations, physical or conceptual interpretation, formula meanings, assumptions, and exam-relevant points.
5. Check homework PDFs for matching problems. If relevant, add a `Homework Problems and Solutions` subsection in the same chapter file.
6. Stop after the requested section. Do not continue to the next chapter or topic until the user asks.
7. When the user asks follow-up questions, revise the same note file in place rather than creating a new file.

## File Organization

Create `notes/` if it does not exist.

Use stable chapter filenames such as:

- `Chapter-03-Band-Theory.md`
- `Chapter-04-Semiclassical-Dynamics.md`

Use the user's existing language and naming convention when one exists. Keep all supplements, corrections, follow-up answers, and homework solutions for the same chapter in that chapter's Markdown file.

For images generated during note writing, put them under a nearby assets directory, for example:

- `notes/assets/`
- `notes/figures/`

Reference local images with paths that work from the Markdown file.

## Note Writing Standard

Write in the user's preferred language. For Chinese course requests, write Chinese notes.

For each concept, prefer this structure:

1. Motivation: what question this concept answers.
2. Setup: assumptions, variables, and notation.
3. Derivation: step-by-step mathematical or physical derivation.
4. Interpretation: what the result means physically.
5. Conditions: when the result is valid and when it fails.
6. Exam points: likely test forms, common mistakes, and formula variants.

Use LaTeX for formulas. Define symbols near first use. Avoid vague explanatory text that does not support derivation or problem solving.

## Homework Solutions

When homework is relevant, include both the problem and the solution. Do not only give final answers.

For each problem, write:

- Source: homework PDF name and problem number or page.
- Problem statement: transcribe or faithfully summarize the problem.
- Given: list known quantities and assumptions.
- Asked: identify what must be solved.
- Solution: show complete derivation with intermediate equations.
- Answer: box or clearly mark the final result.
- Check: include units, limiting cases, or physical interpretation when useful.

If a homework PDF contains multiple related problems but the user requested only one concept, include only the problems that directly exercise that concept. Mention that other homework problems are being deferred.

## Figures

Create figures when they materially improve understanding, such as band diagrams, density of states sketches, lattice vectors, dispersion curves, or wave-packet scale diagrams.

Use the simplest reliable method available:

1. Generate plots or SVGs locally for mathematical curves and diagrams.
2. Use image generation for conceptual illustrations when a generated bitmap is more useful than a schematic.
3. Use web image search only when the user permits or when current or public visual references are necessary.

Always label axes, quantities, and units when drawing physics plots.

## Update Behavior

When the user asks a question about an existing note:

- Re-open the chapter file.
- Add, replace, or refine the relevant subsection in place.
- Preserve unrelated user or prior content.
- Keep section numbering coherent after insertions.
- Verify the file contains the new concept or formula before reporting completion.

When the user changes chapters, start a new Markdown file for the new chapter.

## Completion Check

Before claiming the note update is complete, verify:

- The correct chapter Markdown file exists.
- The requested topic is present and scoped correctly.
- The main formulas and derivations are written in LaTeX.
- Relevant homework problems and detailed solutions are included, or explicitly noted as absent.
- Generated figures exist and are referenced correctly.
- No next chapter or unrequested section was added.
