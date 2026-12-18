---
name: ideas-scan
description: Scan past writing for core themes, search the web for new angles, and append fresh article ideas to article_ideas.md
---

Scan the `./src/content` directory to identify the core themes of my past writing. Search
the web for recently published articles on these subjects. If you find new angles or
trending discussions, append brief article ideas to `article_ideas.md`. Always review
`article_ideas.md` first to ensure you do not add duplicates.

1. Read `article_ideas.md` in full before searching, including struck-through ideas that
   have already been written up. An idea that restates an existing entry is a duplicate
   even if the wording differs.
2. Read the essays and thoughts under `src/content/` and note the themes. Update the "Core
   themes" line at the top of `article_ideas.md` only if the themes have actually moved.
   Treat each theme on that line as its own search area. Do not let the newest essays
   decide what to search for.
3. Use live web searches. Do not log an idea from memory. Search every theme on the
   "Core themes" line at least once per run, and always include at least one theme that has
   no entry in the last seven days of `article_ideas.md`. Engineering leadership without AI
   (hiring, one-to-ones, incidents, decision records) counts as its own theme.

   How to search (tested 2026-10-24, sources extended 2026-12-07; broad theme queries and
   phrases like "this week" or "October 2026" returned undated blog posts and old items):
   - Pass `allowed_domains` on every query, so results come from one place that publishes
     dated work. Put the year and month pattern from that site's URLs in the query. Rotate
     through the sources below across runs; do not use only the first one or two each time.
   - Technical leadership:
     - `leaddev.com` (query "engineering leaders"), the Pragmatic Engineer
       (`newsletter.pragmaticengineer.com`, `blog.pragmaticengineer.com`) and `infoq.com`.
     - `cacm.acm.org` and `queue.acm.org` for practitioner research and field studies.
     - `hbr.org` (URLs carry `/2026/11/`). Most articles are paywalled, so a figure from HBR
       needs the full text before it is logged, and sponsored pages (`/sponsored/`) are
       vendor content.
     - `knowledge.wharton.upenn.edu` (Knowledge at Wharton) and `ccl.org` (the Center for
       Creative Leadership's Leading Effectively articles) for research-backed management
       pieces. Follow a reported finding to the study before logging it.
     - `sloanreview.mit.edu` (MIT Sloan Management Review). One of its pages said it would
       cease publishing on 30 November 2026, so check before relying on it for new items;
       the archive is still useful for research-backed pieces.
     - `cio.com` for executive surveys and case studies. Many are vendor-sponsored, so name
       who ran the survey.
     - `news.gallup.com` and `gallup.com/workplace` for manager and engagement surveys.
       These are one firm's surveys, so name Gallup and the sample.
     - Delivery research: `dora.dev` (DORA's State of DevOps reports and research posts),
       `thoughtworks.com/radar` (the Technology Radar, twice a year; volume 35 is November
       2026, and it is an opinionated consultancy view, not a study) and `thenewstack.io`
       (platform engineering and delivery reporting, often relaying vendor surveys).
     - Practitioner writing, as argument rather than evidence: `lethain.com` (Will Larson),
       `randsinrepose.com` (Michael Lopp), `theengineeringmanager.com` (James Stanier),
       `charity.wtf` (Charity Majors), `martinfowler.com` (dated "Fragments" posts) and
       `highscalability.com` (architecture breakdowns). These post irregularly, so they
       will often have nothing new.
     - Background, not news: `staffeng.com/guides`, `rework.withgoogle.com` (managers) and
       `dora.dev/capabilities/transformational-leadership` are undated reference material.
       Use them to check or deepen an angle found elsewhere; do not log one as a new idea.
     - `arxiv.org` with a query like "arxiv 2610 software engineering developers study" (2610
       is October 2026, 2611 is November, and so on) or "psychological safety", "code
       review", "documentation", "architecture decision records", "hiring" for non-AI angles.
   - Documentation and prompting: `arxiv.org` (cs.CL, cs.SE) with the same month code, plus
     `mediawiki.org`, `stackoverflow.blog` and `survey.stackoverflow.co` for developer
     surveys.
   - Mythology and ancient history:
     - News: `archaeology.org` (query "archaeology.org news 2026/10"), `phys.org` (query
       "phys.org news 2026-10 ancient history classics"), `sciencedaily.com` (URLs carry
       `releases/2026/11/`), `smithsonianmag.com` (Smart News), `livescience.com`,
       `thehistoryblog.com`, `heritagedaily.com` and `theconversation.com`.
     - Press releases, which are closer to the source than the news sites that relay them:
       `eurekalert.org` (archaeology subject page).
     - Scholarship and reviews: `bmcr.brynmawr.edu` for book reviews, `antigonejournal.com`
       (classics essays by scholars; URLs carry `/2026/12/`), `asor.org` (Near East news and
       the Journal of Cuneiform Studies), `biblicalarchaeology.org` (Bible History Daily),
       and `cambridge.org/core/journals/antiquity` (Antiquity's latest issue).
     - Essays and reception: `historytoday.com` and `aeon.co`.
     - Do not use `ancient-origins.net`, and treat `arkeonews.net` as a pointer only: both
       have run claims the specialist literature does not support (see "The Boat on Rock
       29").
   - Resilience and heroism: `infoq.com`, `leaddev.com` and `increment.com` for incident and
     on-call writing, `surfingcomplexity.blog` (Lorin Hochstein's dated readings of public
     incident reports, URLs carry `/2026/09/`), and `arxiv.org` for organisational studies.
   - News sites such as Live Science, Smithsonian, ScienceDaily, phys.org and Archaeology
     Magazine mostly relay a press release or another outlet. Follow the link back to the
     university release, the ministry statement or the paper, and name what you actually
     read.
   - Read the listing first, then open one or two promising items. Run two or three queries
     per theme, not one.

4. Before logging a headline statistic, open the primary source it is attributed to and
   confirm the figure is there. Corroboration from search summaries is not enough. If you
   cannot confirm it, leave the figure out or drop the idea.

   For history and myth ideas, check what an ancient text actually says before logging a
   claim about it. These reference sites publish texts, not news, so use them to check a
   find against its sources, not to look for new items:
   - Ancient texts: Perseus Digital Library (`perseus.tufts.edu`, Greek and Latin with
     translations), the Electronic Text Corpus of Sumerian Literature (`etcsl.orinst.ox.ac.uk`),
     Fordham's Internet History Sourcebooks (`sourcebooks.fordham.edu`) and Yale's Avalon
     Project (`avalon.law.yale.edu`).
   - Myth reference: Theoi (`theoi.com`) quotes the classical sources for each figure, so
     follow it to the passage. D.L. Ashliman's Folklore and Mythology Electronic Texts
     (`sites.pitt.edu/~dash/`) indexes folk tales by motif.
   - Specialist reference: Encyclopædia Iranica (`iranicaonline.org`), British History
     Online (`british-history.ac.uk`), JSTOR (`jstor.org`, often only the first page without
     access), Europeana (`europeana.eu`) and the Library of Congress digital collections
     (`loc.gov`) for manuscripts, objects and images.
   - Use with care: World History Encyclopedia (`worldhistory.org`) is fine for orientation
     but sometimes reproduces a translation without naming the translator, so cite the named
     edition instead. The Internet Sacred Text Archive (`sacred-texts.com`) mostly holds
     nineteenth-century translations that scholarship has moved past, so check a modern
     translation before quoting one. Encyclopedia Mythica (`pantheon.org`) is user-written:
     use it to find a name, then confirm against a source above.

5. Append the new ideas under a single `## YYYY-MM-DD` heading for today at the end of the
   file, in the existing format: `- **Title** (pillar). Two to five sentences.` Name the
   source and its date, say what the angle is, and say how it differs from related ideas
   already logged and from published pieces. If today's heading already exists, add to it;
   never create a second heading for the same date or copy earlier entries under it.
6. Add at most four ideas per run. If a topic already has three or more entries in the
   last two weeks of the file (at the moment, AI agents in engineering teams), add at most
   one more idea on it per run unless it opens a clearly different angle, and put the other
   slots on other themes. If nothing new turned up, add nothing and say so.
7. Edit `article_ideas.md` only. Do not draft the article, create research folders, or
   commit.
8. Report the ideas added, or that there were none.
