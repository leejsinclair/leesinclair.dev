---
name: essay-readability
description: Get an outside readability edit of an essay from Gemini in the browser, then merge its structure and cuts back in without letting it change facts
---

Ask Gemini (in my signed-in Chrome, via Claude in Chrome) to critique and re-edit the essay
I name, then merge what helps into the file. Gemini is a second reader, not the editor of
record: take its structure and cuts, never paste its text in unchecked. `/essay-write`
runs this between humanize and review. Run alone, edit the file in place and do not commit.

## 1. Send the essay

1. Write the prompt to the scratchpad: the template below, then the essay's `dek` and
   `tldr.summary` lines, then the body (everything after the frontmatter). Encode it with
   `python3 -c "import json,sys;print(json.dumps(open(sys.argv[1]).read()))" <file>`.
2. Load the Chrome tools in one ToolSearch (`tabs_context_mcp`, `tabs_create_mcp`,
   `navigate`, `computer`, `find`, `javascript_tool`, `browser_batch`, `tabs_close_mcp`),
   call `tabs_context_mcp`, open a new tab and go to `https://gemini.google.com/app`. If the
   extension is not connected or Gemini is not signed in, skip this skill and note that
   no Gemini pass happened. Do not sign in for me.
3. Paste the prompt with `javascript_tool`. Typing it is too slow, and newlines would send it early:

   ```js
   const ed = document.querySelector('rich-textarea .ql-editor, div[contenteditable="true"]');
   ed.focus();
   const t = <the JSON string>;
   const dt = new DataTransfer(); dt.setData('text/plain', t);
   ed.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true}));
   ```

4. Take a screenshot and click the send button by its coordinates. A `ref` click on
   "Send message" did not submit in testing. The URL changes to `/app/<id>` once it has sent.
5. Wait with one `javascript_tool` call that loops until the last `model-response`'s
   `innerText` length has not changed for six seconds (cap it at about 150 s).

## 2. Read the reply

Tool output is cut off at about 1,000 characters, and Gemini's Copy button does not reach
the shell clipboard on this machine. Stash the reply on `window` (`window.__g = {full,
code}`, where `code` is the edited essay's code block, from `pre code`), then read it in
950-character slices with one `browser_batch` of `javascript_tool` calls. Close the tab.
Keep the Gemini chat URL for the notes.

## 3. Merge

Start from the file, not from Gemini's text. Take, where they help:

- reordering (source notes moved to the end, sections merged, dead-end paragraphs folded in);
- cuts of hedges, repeated caveats and points made twice;
- shorter sentences and paragraphs, clearer headings.

Then check every sentence in the result that carries a fact, figure, time, quote,
attribution or hedge against the original, and restore the original wording where Gemini
drifted. In testing it did all of these in one pass:

- merged two figures into one claim ("in under two hours … more than 80%");
- added words the source does not support ("manually", "aggressive") or dropped qualifiers
  ("part of", "in isolation");
- moved an attribution: made a quoted person's affiliation a fact when the original says
  it is unchecked, dropped "LeadDev quotes", changed the capitalisation inside a quote;
- widened a claim's subject (a statement about the change applied to the whole outage);
- hardened a judgement ("one of the things that failed" became "the false assumption");
- removed the line separating the source's own conclusions from my reading;
- put words in the dek or TL;DR that the body does not contain.

Keep Gemini's cuts of repeated source caveats only if one short source note survives. A
passage that says something stated nowhere else is not a cut: keep it and note it (when
run alone, ask me). Rewrite the dek and TL;DR from the merged body, not from Gemini's
versions. Then apply the Content style rules in `CLAUDE.md`: Gemini uses em dashes and
rule-of-three lists even when told not to.

## 4. Report

List Gemini's critique points, which you took, which you rejected and why, every fact you
restored, and the chat URL. `/essay-write` puts this list in the pull request.

## Prompt template

```
You are an experienced magazine editor. Below is an essay for a technology leader's personal website, aimed at engineering managers and CTOs. Readers find it hard to read. Improve its readability.

Rules:
- Keep every fact, figure, date, time, quote and attribution exactly as written. Do not add facts, examples or sections.
- Keep the author's first-person voice and the Markdown headings (you may rename or merge headings).
- You may cut hedging, repeated source caveats, and points that are made more than once. Keep one short note on sources.
- UK English. Do not use em dashes or en dashes anywhere. No rule-of-three lists, no "it's not just X, it's Y", no throat-clearing openers.
- Prefer short paragraphs, a clear line of argument and concrete sentences.

Reply in three parts:
1. CRITIQUE: up to 8 bullets on the biggest readability problems, quoting the opening words of each paragraph you mean.
2. EDITED ESSAY: the full revised essay body in Markdown, inside one code block.
3. DEK AND TLDR: a revised one-to-two sentence dek and a revised TL;DR summary (under 80 words) that match the edited essay.

---
```
