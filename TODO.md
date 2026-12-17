# To-do

Only pending work. Finished work, with its details, is in [`DONE.md`](DONE.md);
open source checks are in [`CROSSCHECK_PLAN.md`](CROSSCHECK_PLAN.md). When an
item is finished, move it to `DONE.md` with the date.

## Status

- As of the close of the session of 2026-12-17. **Local commits wait for a
  push** (nine by the end of the day; `git log origin/main..main`). The first three: (1) `5c171cf` — four minor consistency fixes in
  `Logiki_Glossa_Michanes.md`, the full parallel English edition
  (`Language_Logic_Machines.md`, 18 English SVG diagrams in `docs/images/en/`
  and PNGs in `docs/images/en/png/`, `docs/essay-en.html`,
  `docs/Language_Logic_Machines.docx`), `EN`/`EL` switchers and initial
  `docs/index.html` update (`DONE.md`); (2) `fe89b92` — updated essay card on
  `docs/index.html` (16-section scope, 18 diagrams/photos/bibliography,
  direct Greek and English links in the card footer) and publishing-plan
  pointer below; (3) unlinked interactive 2D animation prototype (`docs/story.html`,
  Acts I–II of the planned 9-act visual narrative, bilingual EL/EN, light/dark
  site tokens, deterministic clock for MP4 export) and its next-session notes
  below. Both essay editions and `docs/index.html` are built and checked
  (`tools/build_all.py --check` exits 0; `tools/check_page.py` finds no fault
  across `essay-en.html`, `essay.html`, and `index.html`). Note: untracked
  local files `Tractatus Logico-Philosophicus/Tractatus Logico-Philosophicus (English).md`
  and `docs/Logiki_Glossa_Michanes.pdf` were left untouched.
- Later the same day (Claude): the Gemini work was reviewed (`REVIEW_EN_EDITION_2026-12-17.md`, local, untracked) and the copyright decision applied (`DONE.md`; ledger, EN1–EN4). The ten errors of its §2 were fixed the same day with the owner (ledger, EN5–EN14; the Dijkstra sentence in the Greek too). The losses of nuance (§3 of that file) and the three points on the Greek side (§5) were settled later the same day with the owner (`DONE.md`; ledger, EN15–EN38). The style points (§4) followed the same evening (ledger, EN39–EN43), so the review is applied in full; the English edition waits only for the owner's decision to push. The story prototype is the last commit (`fce52bf`), so the commits before it can be pushed without it.
- Earlier push (2026-12-09, owner): everything up to `3da7b68` is live.
- Next session: the owner to read the new English edition (`docs/essay-en.html`
  / `Language_Logic_Machines.md`) and the 7–9 December Greek changes on the
  page, decide on pushing to `main`, and check the narrow-phone header and
  labs of the Tractatus page (follow-ups, point 9). Then: the open checks
  below, or choice C (the *Investigations* part) under «Next session».
- Publishing plan (`Publishing phase/PUBLISHING_PLAN.md`, local only,
  drafted 2026-12-17): settled on dual-track self-publishing (GitHub Pages
  living edition; PDF + EPUB of all 16 sections to OpenBook.gr in Greek and
  Internet Archive + Zenodo in English; no journal pitching; first-draft map
  of 10 independent free Medium articles in 5 waves of 2). Paused until
  after the January 2027 Riemann check, re-discussion of the Medium map with
  Claude, and progress on the *Investigations* part.
- The Riemann status was read at the source on 9 December 2026 (ledger,
  V8); next at the first session of January 2027, or sooner if sections
  14–16 are revised (`CROSSCHECK_PLAN.md`).
- The session-by-session status that this file carried from 18 November to
  9 December 2026 was moved on 2026-12-09, as it stood, to the end of
  `DONE.md` («Status log, 2026-11-18 to 2026-12-09»), together with two
  finished sections of 24 November. This file holds pending work only.

## Next session: checks and source searches (from 2026-12-04)

Asked for by the owner at the close of the session of 3–4 December. The full
wording of each open item is in `CROSSCHECK_PLAN.md` («From the review of
2026-12-03»); the rows are F1–F26 in the ledger. Section numbers are the new
ones (sixteen sections). In order:

1. **Before any push: look at the page.** Done on 2026-12-07 (`DONE.md`).
   Still open: the owner to read the whole page after the split.
2. **Facts that rest on a search summary: read them at a page.** Done on
   2026-12-07 as far as the open web allows (`DONE.md`; ledger, H1–H5): the
   *PNAS* entry corrected, the rest confirmed and left as it is (owner).
   Still open: Rorty's introduction to *The Linguistic Turn* and Bergmann's
   essay of 1953, which need the books (H5); a second source for the day of
   Hilbert's address (H3).
3. **The surveyable proof (§14; F3, F4, F6).** Not read: Tymoczko (1979)
   itself (the essay follows the SEP); Mühlhölzer (2006), Shanker (1987),
   Marion (2011), Büttner (2017, full text), Secco and Pereira (2017). They
   need a library login or copies from the owner. Read them before any
   reading of the remark is ever stated, and to confirm that «Δεν μιλούσε
   για μηχανές»-type cautions are not needed beyond the two the text has.
   Also: the printed *Remarks* (Part III §1 in the revised edition of 1978;
   which section holds the Russell example); how the Greek translations of
   the *Investigations* render *übersichtlich* at §122, against the essay's
   «ευσύνοπτη»; which version of the four-colour proof Gonthier formalised;
   whether a proof without a computer is known (the essay does not say).
4. **The eleven entries added to the sources (F26).** Done on 2026-12-07
   (`DONE.md`; ledger, H6–H16): all eleven attributions stand; Kreisel's
   pages corrected (135–158) and the resolute reading dated to the late
   1980s (owner). Still open: the paper of Grelling and Nelson itself, the
   page of Davis (1958), and the six modern books, read only through
   summaries and reviews (`CROSSCHECK_PLAN.md`).
5. **The Riemann result (F7).** Read at the source on 3, 7, 8 and 9 December 2026 (ledger, J17, L14, V8); next
   at the first session of January 2027, or sooner if sections 14–16 are
   revised. Then also read arXiv:2612.00887 and the second *Scientific
   American* piece, both seen in a search only, and look again for a written
   proof, human review, a statement of the Clay Institute or of Anthropic,
   or a reported flaw. Reset the dated line of section 14 if anything
   changes.
6. **Left for the reader on purpose, so only if the owner reopens it:** the
   link between the «καθολικά» of §2 and the family resemblances of §11
   (Bambrough, 1961, not read; F16).
7. Everything older that is still open stays in `CROSSCHECK_PLAN.md`,
   including the dated facts of section 15 that are likely to change (the
   court cases, the appeals on training data).

## Tractatus page: follow-ups to the review of 2026-11-21

Set by the owner on 2026-11-21 for the next session. The redesign was
pushed on 2026-11-24.

1. **Commentary.** Done on 2026-11-21 for the whole text (`DONE.md`):
   the six passages and what the rewrite had dropped, compared with
   the old text
   (`git show 9375bb0:"Tractatus Logico-Philosophicus/TRACTATUS_LOGICO_PHILOSOPHICUS_ANALYSIS_1-7.md"`).
   Still to do: commentary beyond what the old text had was added only
   for the six passages; the owner to say where more is wanted. (The
   group paragraphs now state every proposition in their heading:
   done on 2026-11-21, `DONE.md`.) For 6.4–6.54 the commentary from the
   «Διάλεξη για την Ηθική» was added on 2026-11-22 (`DONE.md`; ledger,
   Φ1–Φ3). The lecture and Waismann's notes of 1929–1930 will serve the
   route from 1929 later.
2. **Greek translations in the 150 quote cards**: done on 2026-11-21
   (`DONE.md`; ledger, Τ7–Τ9). The paraphrases in the group
   paragraphs were read against the German the same day (ledger,
   Τ11–Τ13). The two paragraphs that pass had left long (5.41–5.4541
   and 5.55–5.5571) were split on 2026-11-22, with 5.452, 5.552 and
   5.557 as quote cards (`DONE.md`; ledger, Τ14). The owner read
   the Greek of the three cards and agreed (2026-11-22).
3. **Quotations cut short**: done on 2026-11-21 (`DONE.md`; ledger,
   Τ1–Τ3). The check script is not in the repository; see point 6.
4. **Ledger**: done on 2026-11-21; all corrections stand (`DONE.md`;
   ledger, Τ10).
5. **Visual check**: done on 2026-11-21 in headless Chrome (`DONE.md`).
   For the owner, on a real phone: hyphenation of the justified text,
   and whether the three text figures (5.5423, 5.6331, 6.341) align
   on Android.
6. **Builder**: the German of the quote cards is checked by the build
   since 2026-11-22, against the LWP text kept in
   `tools/tractatus/tlp_de.json` by the owner's decision (`DONE.md`;
   ledger, Τ15–Τ16). Still open, if wanted: the same check for Ogden's
   English (the Gutenberg extract is too scrambled to serve as it is; the
   LWP has the English in templates too, `…-paragraph-en-N` to be
   confirmed), and for the German quoted inside the group paragraphs.
7. **Outside readings to compare with ours** (four links saved by the owner in
   `Tractatus Logico-Philosophicus/`, untracked):
   <https://wittgenstein.be/en/books/tractatus-logico-philosophicus/>,
   <https://www.sparknotes.com/philosophy/tractatus/>,
   <https://readtractatus.com/>, <https://iep.utm.edu/wittgens/#H2>.
   Differences go to the ledger with a verdict; where good
   sources disagree, an «Ερμηνευτική σημείωση».
   Done on 2026-11-22 for the IEP and wittgenstein.be (`DONE.md`;
   ledger, Χ1–Χ8). SparkNotes, which refuses automated requests,
   was read on 2026-11-22 through the owner's browser: nothing in it
   contradicts the analysis (ledger, Χ9–Χ11). Three of the points it raised were checked in
   better sources and added as notes (ledger, Χ13–Χ15; `DONE.md`); a
   fourth (3.03 and contradictions) was not pursued and the fifth
   (use at 3.326–3.328) waits for the *Investigations* part.
   readtractatus.com is a viewer of the text with no commentary, so
   there is nothing to compare.
8. **`Κιντή_Σκάλα_Tractatus.pdf`** (local, git-ignored): done on
   2026-11-22 (`DONE.md`; ledger, Φ4–Φ10). Still open: Hacker's article
   of 2015 and Engelmann's memoir, read only through her
   (`CROSSCHECK_PLAN.md`).
9. **Narrow phones** (found by `tools/check_page.py` on 2026-12-09):
   done the same day (`DONE.md`): the header, the KaTeX overflow, and
   then the two lab widths and the tree card of 6.02; the tool finds no
   fault at 320, 360 and 375 px. Still open, if wanted: the series of
   6.02 scrolls inside its Greek card on a 320 px screen, and would
   wrap if the Markdown gave each term as a formula of its own (a
   change to the text, for the owner); the side panel of the tree
   (`#peekDrawer`) is not measured by the tool.
   For the owner, on a real phone: the header of the Tractatus page,
   where «Σκοτεινό θέμα» now drops to a second row on narrow screens;
   and the Paris lab and the tree filter, seen so far in headless
   Chrome only.

## Next session

**Start with the essay, not with the third part** (owner, 2026-11-18).
On 2026-11-21 the owner put the Tractatus follow-ups above on the next
session; the choice below is still open.

1. The owner is checking the essay passage by passage (2026-11-19:
   sections 5, 8, 12 done, and the Gemini review taken through;
   `DONE.md`). Continue if the owner has more. Until the essay checks
   are finished, do not read or start anything for the *Investigations*
   part (`Philosophical Investigations/`, `RESEARCH_NOTES.md`, the OCR
   files).
   At the end of the session of 2026-11-19 the owner left this choice
   for the next session: (A) Claude does the open essay checks that can
   be done online (`CROSSCHECK_PLAN.md`: modern life dates, Tarski and the
   diagonal lemma, Boole's wording); (B) the owner continues the passage
   checks; (C) the essay checks are declared finished and the
   *Investigations* part starts (points 5–6 of §6 in `RESEARCH_NOTES.md`,
   then stage 1).
   (A) was done on 2026-11-23 (`DONE.md`; ledger, Ψ1–Ψ4); B or C is
   still open. The essay checks still open in `CROSSCHECK_PLAN.md`
   need books or are blocked (Turing's lecture number, Minsky and
   Papert, EDGAR).

Then, for the *Investigations* part (no writing of the third part yet;
owner, 2026-11-17):

2. Questions 1–4 of §6 in `RESEARCH_NOTES.md` answered by the owner on
   2026-11-18: arc 1 with the *Blue and Brown Books* at the centre and a
   short account of the route from 1929 (the *Philosophical Grammar*
   named as Rhees's edition); key sentences quoted from the manuscripts
   with page and date, naming the published book; each interpretive
   note in the arc where it belongs; Part II deferred until more sources
   are searched. Still to discuss: points 5 (*Über Gewißheit*) and 6
   (library access).
3. Then settle stage 1.

## Third part: the *Philosophical Investigations*

Decided by the owner on 2026-11-17, after reading the Gemini 4 Argon
proposal (assessed in this session; its errors are in the ledger, "The
Gemini proposal for the *Investigations*, checked"; the file was then
deleted).

- **Scope: a focused companion**, not a twin of the Tractatus page.
  Commentary on about 50–60 central remarks, grouped in thematic arcs;
  Part II as one section, with a note that its status is debated
  (Hacker–Schulte print it as *Philosophy of Psychology – A Fragment*);
  *Über Gewissheit* as a short epilogue; two or three labs at the end.
  Essay §10 and the Tractatus epilogue link to it and are not repeated.
- **Page: generated, like `essay.html`.** One Markdown source,
  `Philosophical Investigations/PHILOSOPHICAL_INVESTIGATIONS_ANALYSIS.md`
  (LF), and a new `tools/build_investigations_html.py` that reuses the
  essay builder's tokens, tabs and search; added to `build_all.py` and
  `--check`. Nothing on the page is hand-written.
- **Quotations: key sentences only.** For each remark, the one or two
  sentences that matter in German (LWP text, §§1–693), with our own Greek
  translation. Christodoulidis (Papazisis 1977) for single terms only, as
  with Kitsopoulos; English only for standard terms ("language-game").
  No whole remarks.

Arcs (from the proposal, kept): 1. introduction: the bridge from the
*Tractatus* (the *Blue and Brown Books*, 1933–35, as the most readable of
the middle-period texts, not the only one; owner, 2026-11-17), the 1945
preface, how to read the book, table of terms; 2. §§1–38 Augustine, builders, language-
games; 3. §§39–64 names, simples, meaning as use; 4. §§65–88 family
resemblances, vagueness; 5. §§89–133 philosophy, *übersichtliche
Darstellung*, therapy; 6. §§138–242 understanding and rule-following
(«Ερμηνευτική σημείωση» on Kripke and his critics); 7. §§243–315 private
language; 8. §§316–693 and Part II xi, thinking, intention, seeing-as;
9. epilogue on *Über Gewissheit*, comparison table, bibliography.

Stages, one commit each:

0. Done 2026-11-17: decisions, ledger rows, open checks, `LICENSE` §3.
1. After the research and the discussion above: skeleton of the
   Markdown, arc 1 (the middle period: *Blue and Brown Books*, and the
   *Big Typescript* and *Philosophical Grammar* as the owner decides
   after the research) and the table of terms against Christodoulidis
   (OCR in `ocr_local/investigations/`, page images).
2. Arcs 2–3. 3. Arcs 4–5. 4. Arcs 6–7. 5. Arc 8 and the epilogue
   (*Über Gewißheit*: LWP text; Part II: printed wording and PPF
   numbers still needed, see `CROSSCHECK_PLAN.md`).
6. Build script, cover card on `docs/index.html` (a placeholder card,
   without a link, is there since 2026-11-25: give it the link, the
   `<a>` element and the normal style), links from essay §10,
   the Tractatus epilogue and the page headers; `README.md`, `CLAUDE.md`.
7. Labs, two or three, chosen then (candidates: the rule-following
   sequence of §185, the beetle box of §293, the duck-rabbit).

Not published until the owner says so: stages may be committed and kept
local, or pushed with the page not yet linked from the cover.

## Visual story: 2D animated companion (prototype)

Started 2026-12-17 as an unlinked prototype at `docs/story.html` (bilingual
EL/EN HTML5 Canvas animation using the site's light/dark design tokens and a
deterministic clock `window.__STORY__.seek(t)` for future 60fps MP4 capture).
Covers Acts I–II (Antiquity/Leibniz and Boole/Frege/Russell's 1902 letter) of a
planned 9-act narrative matching the Introduction-to-Epilogue arc.

Owner review (2026-12-17) — work for a future session before integrating into
the site:

1. **Slower pacing**: give viewers noticeably more time on each beat to read
   the captions and absorb the schematics.
2. **Richer visual craft**: deepen the animation choreography and transitions
   in Acts I–II before expanding to Acts III–IX.
3. **More creative sound design**: replace the basic Web Audio cues with a more
   expressive procedural soundscape.
4. **Voice-over narration**: plan and add synced spoken narration (EL and EN)
   at a later stage.
5. **Site integration**: once refined and expanded, link from `docs/index.html`
   and the essay pages, and add `story.html` to `tools/check_page.py` (or
   modularise under `tools/story/`).

## For the owner to decide

1. A custom domain name for the site: to be discussed once the
   *Investigations* part is finished (owner, 2026-11-17).

2. A standalone version of the essay (owner, 2026-11-28): if one is
   made for readers outside this site, the parts specific to
   Wittgenstein that do not bear on the thread of language, logic and
   machines can be dropped or shortened there (the reception in §10
   first). On this site they stay; reviews that ask to condense §10
   are answered by this note. When the *Investigations* page has its
   own account of the reception, decide whether the essay keeps
   «Μαρξιστές και εγελιανοί αναγνώστες» (now in §11) or points to it
   (owner, 2026-11-29, after a sixth review asked to move it).

3. The strike on the school in Minab (28 February 2026) as a case for
   §15 (owner, 2026-11-29): left out, because the role of the targeting
   software rests on anonymous sources that disagree and the US report
   is unpublished (ledger, Q14). Look again if the report is released.

## Needs printed books or library access

See [`CROSSCHECK_PLAN.md`](CROSSCHECK_PLAN.md): C3 (a second
Pears–McGuinness copy) and the weakly sourced points of the essay.
