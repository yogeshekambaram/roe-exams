---
name: roe-page-hacking
description: Read the TDS ROE exam page completely and find answers hidden in it — trick questions with a hidden "real question" (display:none div, HTML comments, other languages), server-rendered per-student values (your token, encoded strings, seeds) in HTML/data- attributes/JS/network, and collaboration questions ("Collaborative Token Exchange", collect classmates' tokens). Use when a question says "things are not as they appear", "look beneath the surface", "it's partly hackable", "rendered by the server in HTML", asks you to share/collect tokens, or when a value the question refers to is not visible.
---

# Reading and "hacking" the exam page

The exam itself says: *"It's partly hackable. It's possible to get the answer to some questions by hacking the code for this quiz. That's allowed."* Inspecting the page is legitimate. Never bypass login, never submit as another student, and never type credentials.

## 1. Capture every question completely (Claude in Chrome)
- `get_page_text` **skips collapsed content**. First run JS: `document.querySelectorAll('details').forEach(d=>d.open=true); document.querySelectorAll('.collapse').forEach(c=>c.classList.add('show'))`. Rules, hints, pitfalls and even **data tables** (e.g. the 62-region city list) hide in these sections.
- Huge inline data (e.g. 5000-line regex files) overflows `get_page_text` (50k limit). Shrink only the giant leaf blocks in the DOM (text > 20k chars → first 12 lines + "[truncated]"), then read. Get the real data from the download links. A reload restores the DOM.
- `javascript_tool` output is capped (~1.5k chars) and is **blocked if it contains URLs with query strings / cookies**. Strip `?…` from URLs and return small JSON summaries.
- Question cards: `#questions .card`. Field ids look like `q-<slug>-server` (`-server` = server-rendered/checked).
- Save each question verbatim to `spec.md` (or `past-exams/<exam>/qNN-<slug>.md`) before working.

## 2. Hidden-content sweep (run on any suspicious question)
For the question card, list:
- elements with `display:none`, `visibility:hidden`, `opacity:0`, tiny font, off-screen position, or same colour as the background
- HTML comments (skip lit-html markers `?lit$…$`). Example: a comment saying 真正的问题在这里 ("the real question is here") sat next to a hidden div
- `data-*`, `title`, `aria-label`, `placeholder` attributes (placeholders often reveal the **answer format**, e.g. `{"decoded":"decodedstring|ABCDE"}`)
- `<script>` / module source for the question, plus network responses (XHR/fetch) when the question loads

```js
const c=[...document.querySelectorAll('#questions .card')].find(x=>x.textContent.includes('TITLE'));
const hid=[...c.querySelectorAll('*')].filter(e=>{const s=getComputedStyle(e);return e.textContent.trim()&&(s.display=='none'||s.visibility=='hidden'||s.opacity=='0'||parseFloat(s.fontSize)<3)}).map(e=>e.textContent.trim().slice(0,300));
const w=document.createTreeWalker(c,NodeFilter.SHOW_COMMENT),com=[];while(w.nextNode()){const v=w.currentNode.nodeValue.trim();if(!v.startsWith('?lit'))com.push(v)}
JSON.stringify({hid,com})
```

## 3. Trick questions ("Simple Question")
- The visible question ("How many continents are there?") is bait. The hidden div holds the real one, often in **another language** (e.g. Chinese: "In SQL, which keyword deletes all rows from a table?"). Translate it, then answer **the hidden question**, in the format the visible field expects (usually one word / number).
- ⚠ If the hidden question has more than one defensible answer, give the user the options with the reasons, and use Check to decide.

## 4. Server-rendered per-student values
- "Your own token is rendered below by the server in HTML". The value is in the card's HTML even when it isn't obvious: search `innerHTML` for a 10-character token pattern, `data-` attributes, or hidden inputs.
- Encoded strings, seeds and parameters for decoding questions may live in the HTML/JS rather than the visible text. Find them here, then decode with `roe-formula-puzzle`.
- After the exam ends, these values may no longer be rendered. Capture them DURING the exam.

## 5. Collaboration questions ("Collaborative Token Exchange")
- Score is usually `min(unique_valid, cap)/cap` (e.g. 500 of a 1,000-token pool). This is a **social** task: share your token on the course Discourse / a class sheet, and collect others' tokens.
- Help the user build the submission: dedupe, keep only the valid shape (e.g. `^[A-Za-z0-9]{10}$`), include their OWN token, and output one accepted format (`{"tokens":[...]}`, JSON array, or one per line).
- Don't scrape other students' private data or brute-force the server. Only use tokens people shared voluntarily. Check early, because invalid tokens may reduce the count.
- ⚠ Posting the user's token publicly is a "publish" action, so ask first.

## Output
State where the answer or real question was found (element / comment / attribute), the exact text, and the answer in one code block in the required format.
