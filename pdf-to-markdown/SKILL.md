---
name: pdf-to-markdown
description: Convert scholarly papers and technical PDFs into faithful Markdown while preserving reading order, equations, figures, captions, references, and publication context. Use for full-paper transcription or PDF-to-Markdown workflows, especially when publisher HTML/XML, LaTeX sources, or scientific OCR tools can improve accuracy; do not trigger for ordinary summaries or notes-only requests.
---

# PDF to Markdown

## Outcome

Produce a source-grounded Markdown transcription that a reader can compare against the version-of-record PDF. Preserve content and logical order rather than page layout. Keep the transcription separate from interpretation, translation, or reading notes unless the user asks to combine them.

## Core Rule

Use a **source-first, PDF-audit** workflow:

1. Prefer reliable structured sources over PDF OCR.
2. Select the best authority separately for text, equations, figures, and publication metadata.
3. Use the version-of-record PDF to adjudicate order, completeness, and version differences.
4. Use OCR tools only for missing material and independent coverage checks.

Do not treat agreement among OCR systems as stronger evidence than publisher or author source files.

## Before Conversion

On this machine, use `/Users/eris/Documents/projects/Research-Tools/pdf-ocr` only for PDF-to-Markdown preparation, OCR, and conversion checks. Use its `.venv/bin/python` for `pipeline.py` and `prepare.py`. Formal computation (Mathematica and Python numerical/symbolic work, including SOS/SDP) belongs to `/Users/eris/Documents/projects/Research-Tools/symbolic-computation`; its Python entry is `/Users/eris/Documents/projects/Research-Tools/symbolic-computation/bin/python`, and its Mathematica entries are `bin/mma` / `bin/WolframKernel`. Keep NumPy, SciPy, SymPy, mpmath, and Torch in the OCR environment where OCR dependencies require them.

Read repository instructions and inspect the destination object before writing. Preserve the user's existing organization and naming rules. Determine the requested scope: main article only, article plus supplementary material, or selected pages.

Identify the paper from its DOI, title, authors, journal, and publication date. Record the exact PDF used and distinguish the version of record from preprints, accepted manuscripts, and later revisions.

For a complete paper conversion, read [references/source-first-workflow.md](references/source-first-workflow.md) before choosing sources or tools.

## Source Discovery and Authority

Look for sources in this order, stopping when the available evidence is sufficient:

1. Publisher JATS/XML or full-text HTML with MathML/MathJax.
2. LaTeX source corresponding to the version of record.
3. Author or repository LaTeX source, such as an arXiv source package.
4. EPUB or other structured full text.
5. Embedded PDF text and vector images.
6. OCR or vision extraction from rendered PDF pages.

Do not assume an arXiv source matches the published paper. Compare version dates, section order, equation count, figure count, and several distinctive passages before using it. When sources differ, preserve the published PDF's content and disclose the secondary source's role.

Build an authority matrix before merging:

- **Body text and references:** version-of-record XML/HTML when available.
- **Equations:** publisher MathML/MathJax or matching LaTeX; use the PDF for visual confirmation.
- **Figures:** publisher originals or matching source-package figures; use PDF extraction only as fallback.
- **Reading order and end matter:** version-of-record PDF.
- **Metadata:** DOI landing page and PDF front matter.

## Conversion

Preserve the paper's title hierarchy, paragraph order, numbered equations, figures, captions, tables, theorem statements, Methods, data/code availability, acknowledgements, author contributions, competing interests, and references when they are present in scope.

For Markdown Preview Enhanced and ordinary MathJax compatibility:

- Use `$...$` for inline mathematics.
- Use standalone `$$` blocks for display mathematics.
- Put equation numbers inside display blocks as `\tag{n}` when the paper numbers them.
- Prefer standard MathJax commands and resolve source-only macros.
- Do not replace recoverable equations with screenshots.

Place each figure near the paragraph where it appears in the paper. Use relative image paths, retain complete captions, and keep paper figures separate from diagrams later created for notes.

Keep uncertain text visible and traceable. Never silently invent missing symbols, formula terms, citations, or image labels.

## PDF Fallback and Cross-Checks

When structured sources are missing or incomplete, use complementary extractors rather than a single OCR result:

- Use Marker or an equivalent layout-aware converter for primary reading order and figure placement.
- Use MinerU or an equivalent independent pipeline to detect omitted paragraphs, equations, tables, and images.
- Use Nougat or another scientific OCR model only as an additional formula reading.

Treat repeated text, implausible symbol substitutions, broken subscripts, missing equation numbers, and sudden vocabulary changes as OCR failure signals. Nougat output in particular must not overwrite reliable MathJax, LaTeX, or visually confirmed PDF content.

If no source resolves a region, save a page crop in a manual-capture directory and list the unresolved page and region in the manifest. Ask the user for manual transcription only after exhausting available structured sources and visual inspection.

## Recommended Output

Adapt to repository rules, but prefer this source bundle when the user has not specified another layout:

```text
sources/
├── paper.pdf
├── paper.md
├── article.html or article.xml       # when used
├── author-source.tex                 # when used for verification
├── article-images/
├── manual-capture/
└── conversion-manifest.yml
```

The manifest should identify source URLs and versions, file checksums when practical, tools and versions, expected and observed counts, formula authority, unresolved regions, and manual work still required.

## Verification

Verify in layers before claiming completion:

1. Compare title, authors, abstract, headings, and end matter with the PDF.
2. Confirm paragraph and figure order page by page, especially for multi-column layouts.
3. Count numbered equations, figures, tables, and references against the source.
4. Compare extracted display equations with the authoritative MathJax or LaTeX source.
5. Compile formulas with the target renderer or an equivalent MathJax configuration. If that is unavailable, perform delimiter checks and disclose the remaining preview check.
6. Verify every local image link resolves and inspect every extracted figure.
7. Run repository-specific link, lint, and build checks.

Run the bundled structural audit when applicable:

```bash
python scripts/audit_markdown.py path/to/paper.md \
  --expected-equations 43 \
  --expected-figures 9 \
  --expected-references 42 \
  --require-equation-tags
```

This audit supplements source comparison and visual review; it does not prove semantic correctness.

## Completion Standard

Report the final Markdown and source bundle, the evidence used for formulas and figures, validation results, and every unresolved item. A conversion is complete only when the requested content is present in order, formulas render, image links resolve, expected counts match, and the remaining manual-capture list is empty or explicitly handed to the user.
