# Wittgenstein study folder — instructions for agents

Greek-language study material on Wittgenstein's *Tractatus Logico-Philosophicus*.
At the start of a session read `README.md` (layout and workflow), `TODO.md`
(pending work) and `CROSSCHECK_PLAN.md` (open source checks). Finished work is
in `DONE.md`, and every claim already checked, with its source and verdict, is
in `CROSSCHECK_DONE.md`: open those two only to recheck or ground something.
When an item is finished, move it from `TODO.md` to `DONE.md` with the date;
when an open check is settled, record its row in `CROSSCHECK_DONE.md` and
remove it from `CROSSCHECK_PLAN.md`.

## Agent memory

Notes that an agent keeps between sessions (how the owner wants to work, tool
pitfalls, where sources can be reached) are kept in `memory_local/`, inside
the project folder, not in the user profile of one computer. The folder is
git-ignored: it travels when the whole project folder is copied to another
computer, and it is never published.

- At the start of a session read `memory_local/MEMORY.md`, the index with one
  line per note, and open the notes that bear on the task.
- Write new notes and corrections there: one fact per file, with the same
  front matter as the existing notes, and a line in the index.
- If the tool also keeps a memory folder in the user profile, `memory_local/`
  is the authoritative copy. Write to both and keep them the same; where they
  differ, `memory_local/` wins.
- Facts about the work itself (sources, decisions, next steps) do not go
  there: they belong in `DONE.md`, `TODO.md` and the ledger.

## Roles of the files

- `Tractatus Logico-Philosophicus/TRACTATUS_LOGICO_PHILOSOPHICUS_ANALYSIS_1-7.md`
  is the single source of truth. Change the analysis there and nowhere else.
- `docs/tractatus.html` is the human UI, generated in full by
  `tools/build_html.py` from the Markdown source and the modular assets in
  `tools/tractatus/` (styles, labs, philosophers, German terms glossary,
  Pears–McGuinness comparison quotes, scripts): never edit it by hand.
- `docs/` is published as is by GitHub Pages at https://avdiam.github.io/wittgenstein/.
  `docs/index.html` (the cover page) is hand-written.

- `Logiki_Glossa_Michanes.md` is the source of the Greek essay on the history of
  logic, and `Language_Logic_Machines.md` is its parallel English edition.
  `docs/essay.html` and `docs/essay-en.html` (built by `tools/build_essay_html.py`)
  and `docs/Logiki_Glossa_Michanes.docx` and `docs/Language_Logic_Machines.docx`
  (built by `tools/build_docx.py`) are generated from them in full: never edit
  them by hand. Each `##` section of the essay goes to a tab of the page, as
  mapped in `tab_for()`. Figures written in Markdown as
  `![alt](images/file.ext "caption")` (or `images/en/file.svg` in English) are
  stored in `docs/images/` and `docs/images/en/`: `build_essay_html.py` inlines
  `.svg` diagrams into `<figure>` (so they share the page's fonts and light/dark
  CSS tokens) and wraps raster photos in `<figure>`. `build_docx.py` embeds the
  photos and, for each diagram, the PNG copy in `docs/images/png/` (or
  `docs/images/en/png/`): after changing an SVG, run
  `python tools/render_figures.py` (needs Chrome), or the build stops.
  `docs/essay.html` does not load KaTeX, so write mathematical and
  logical notation in plain Unicode (`2 × 3 = 6`, `x² = x`, `¬`, `∧`, `∨`,
  `⊃`, `→`, `∀`, `∃`), never `$...$` LaTeX. The rules below on
  sources, disagreements and tone apply to the essay too. It is written for
  general readers, not for IT or mathematics people. Names are written in
  Latin script, with the Greek form at the first mention of the main figures.
  The first version (`Istoria_Logikis_kai_AI.docx`) was deleted on 2026-11-14;
  it is in git history (`git show 4e50b45:Istoria_Logikis_kai_AI.docx`).

## Workflow

1. Edit the Markdown.
2. `python tools/build_all.py` (needs `markdown-it-py`); it runs the three builds.
3. `python tools/build_all.py --check` must exit 0.
4. Check whether any structured asset in `tools/tractatus/` (labs,
   philosophers, German terms) or `docs/index.html` repeats the fact you changed.
5. Commit the Markdown and the generated files together, one commit per stage
   of work. Pushing to `main` publishes the site: push only when the owner asks.

## Rules

- Never edit `docs/tractatus.html`, `docs/essay.html`, or
  `docs/Logiki_Glossa_Michanes.docx` by hand; the builds overwrite them.
  Change the Markdown sources or the modular assets in `tools/tractatus/` instead.
- Every `##` heading must be mapped: in `target_for()` (`tools/build_html.py`)
  for the analysis, in `tab_for()` (`tools/build_essay_html.py`) for the essay.
  The builds stop on an unmapped heading.
- The repository is public. Do not add material under copyright (such as
  Klement's PDF, which contains the Pears/McGuinness translation; it is kept
  local and git-ignored), and commit with the GitHub noreply address set in
  this repository's git config.
- Quotations of the *Tractatus* are checked against the three PDFs in the folder.
  A claim taken from secondary literature needs a source: record it in
  `CROSSCHECK_DONE.md` with a verdict.
- Where respectable sources disagree, do not pick a winner. Add an
  «Ερμηνευτική σημείωση» that names both readings.
- Keep the tone sober: no exclamation marks, no superlatives, and the numbered
  remarks are "propositions", not "axioms".
- The essay carries two dated lines in italics, «Τελευταία ενημέρωση: …»: one
  under the heading of section 15 («Από τη θεωρία στην πράξη: τρία ερωτήματα») and one under
  «Από τους διαγωνισμούς στην έρευνα (2026)» in section 14, which also covers
  the Riemann proof in the subsection after it. Whenever the text they cover is revised, set the
  line to the date of the revision. It says when the text was last brought up
  to date, not that every fact was checked again.
- The two ends of the essay are kept in step. The introduction announces, in
  this order: Leibniz's plan (its first sentence, with Russell's letter of
  1902); the three questions (words and things, valid inference, mechanical
  reasoning); the schema of tool and limit, with two main kinds of limit
  (self-reference with a negation; Hume's induction), which differ in standing
  (the first are theorems; the second does not say where a prediction fails),
  and two practical ones (feasible time; «είναι» and «πρέπει»); Wittgenstein's
  two phases, and two remarks of his from which the essay takes its measure
  (a proof must be surveyable; justification is an appeal to something
  independent); and the two questions on which the story ends (is a checked
  answer also understood; who checks the checker). The epilogue (section 16)
  closes each of these, names the three forms of independent check (the proof
  checker, the experiment, institutions that can overturn a decision), and
  ends on Frege's reply to that letter. The argument ends there: «Σημείωμα του
  συγγραφέα» is a short personal afterword and carries no part of it. When
  either end is revised, check the other against this list.

## Editing conventions

- Content is written in Greek; conversation with the user is in English.
- Edit the Greek Markdown through a Python script saved to a file, using
  replacements that must match exactly once and abort otherwise. Shell heredocs
  mangle backslashes and quotation marks in this text.
- The Greek and English essays are aligned line by line: line N of
  `Language_Logic_Machines.md` is the translation of line N of
  `Logiki_Glossa_Michanes.md` (each paragraph, heading, table row and list
  item is one line; only the glossary entries are paired by content, since
  the English glossary is in alphabetical order). Keep the two files the
  same length: a paragraph added, split or removed in one edition is added,
  split or removed in the other in the same commit. Reviews compare the
  editions by line range, so a shift breaks them. `tools/check_alignment.py`,
  run by `build_all.py`, fails when the shapes of the lines no longer match.
- Line endings: all Markdown and HTML files (`docs/tractatus.html`,
  `docs/essay.html`, `docs/index.html`) use LF. Read and write UTF-8 with LF
  endings explicitly. `.gitattributes` disables conversion.
- German quotations keep the original spelling of the 1921/1922 text where it
  matters for the argument (for example *transcendental*).
- In the HTML, text is often split by tags such as `<strong>`, so search the raw
  markup before assuming a phrase is absent.
- The page's design tokens, and what each colour and typeface is for, are
  defined in `tools/tractatus/styles.css` (without Tailwind CDN). The essay
  page (`CSS` in `tools/build_essay_html.py`) and the cover page repeat the
  same tokens and share the theme setting (`hw-tlp-theme`). Use the tokens
  (`var(--primary)` and so on) and do not hard-code colours.

## Verification tools

- `python tools/check_page.py` is the visual check of the three pages in
  `docs/`; run it after a round of edits and before a push. It checks the
  HTML (anchors, ids, image files, Markdown markers left in the text,
  quotation marks and brackets that do not close) and then, in headless
  Chrome, every tab at 320, 390, 820 and 1280 px for content wider than the
  screen, images that did not load and figures without a size. Exit 0 means
  no fault. `--shot "essay.html; tab=timeline; text=1948; w=390; dark"`
  writes a picture of one place: look at pictures only for what changed. It
  cannot see hyphenation, smooth scrolling, or the highlight of the section
  being read, and says nothing about the wording.
- Pages in a background Chrome window may not produce frames for screenshots.
  Headless Chrome (`chrome --headless=new --screenshot=... --window-size=W,H URL`)
  works; check widths under about 500 px inside an `iframe`, since Chrome
  windows have a minimum width.
- `pdftotext -layout` regenerates text extracts of the PDFs (figures are lost;
  the three-column Klement layout breaks sentences across lines).
- The Ludwig Wittgenstein Project hosts the German text and the original
  figures: https://www.wittgensteinproject.org/w/index.php/Logisch-philosophische_Abhandlung
- Expected counts: 526 propositions; per section 7 / 79 / 74 / 109 / 151 / 105 / 1.
  `tools/build_html.py` stops unless each number in
  `tools/tractatus/proposition_numbers.json` is covered exactly once, by a
  quoted card or by one group heading (`#### 2.013 – 2.0141, 2.0201 · …`).
- `tools/build_html.py` also stops unless the German of every quote card is
  the German of its proposition in `tools/tractatus/tlp_de.json` (the LWP
  text, refreshed by `tools/fetch_lwp_de.py`). A card gives the whole
  proposition or marks each omission with `[…]`. The check reads words of
  three letters or more, so formulas, figures and punctuation are still
  checked by eye, and the English and the Greek are not checked at all.
