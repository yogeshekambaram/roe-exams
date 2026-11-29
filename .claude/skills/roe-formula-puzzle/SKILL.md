---
name: roe-formula-puzzle
description: Reverse-engineer hidden rules from examples and decode puzzles in TDS ROE — hidden operator formulas (Op(A,B)=Output, "AI Tutor Challenge"), regex golf (match.txt vs reject.txt), Caesar/shift ciphers ("Cipher Trail"), layered/multi-step encodings ("Layered Encoding Challenge", base64/rot/xor/reverse in secret order), and LSB image steganography ("Extract Hidden Message" from RGB pixel data). Use when a question gives examples or an encoded string and asks for the rule, pattern, word or decoded value.
---

# Hidden-rule and decoding puzzles

All of these are all-or-nothing. Always **verify against every example with code** before answering. Save the question to `spec.md` first.

## A. Hidden operator formula (Op(A,B)=Output)
1. Put the example rows into Python as `[(A, B, out), ...]`.
2. Brute-force candidate families, checking each against ALL rows:
   - linear `p*A + q*B + r`; quadratic `p*A**2 + q*B + r`, `p*A + q*B**2 + r`, `p*A**2 + q*B**2 + r`
   - shifted product `(A + p) * (B + q) + r`, `p*A*B + r`
   - XOR-based `(A ^ B) * p + q`, `(A ^ B) + p*A`; also `|A-B|`, `A % B`, `max/min`
   For linear families use `numpy.linalg.lstsq` and require residuals exactly 0 with integer coefficients; otherwise loop small integers (-20..20).
3. Check symmetry (swap A and B) to rule families in or out.
4. Accept only a formula that reproduces EVERY example. If several fit, report all and ask which the tutor confirms.
5. Tutor (700-char limit): state the hypothesis, e.g. "I think ZOK(A,B) = 3*A^2 - 2*B + 1; matches all 5 rows. Correct?" Never ask the tutor for the final number.

## B. Regex golf (match ALL of match.txt, NONE of reject.txt)
Tested as `new RegExp(pattern).test(line)` in **JavaScript**: no flags, no `/…/` delimiters.
1. Get the full files (download links, or page DOM). Don't work from the on-page preview only.
2. Profile with Python:
   - Line lengths and the per-position character sets for match vs reject (`set(l[i] for l in match)`).
   - Repeated substrings at fixed offsets (e.g. chars 7–9 equal chars 19–21) → **backreferences** `(...)…\1`.
   - Cross-position relations: equal/different chars, digit-vs-letter classes, a char that depends on another (checksum-like), counts of a class.
   - For each reject line, find which candidate constraint it breaks; the "one subtle property" per reject line is the list of constraints you need.
3. Build the regex incrementally: anchor `^…$`, fixed classes per position, then groups/backrefs, then lookaheads `(?=…)` / `(?!…)` for global properties.
4. Validate with **node** (JS semantics, not Python `re`):
   ```bash
   node -e "const fs=require('fs');const r=new RegExp(process.argv[1]);const m=fs.readFileSync('match.txt','utf8').split(/\r?\n/).filter(Boolean),j=fs.readFileSync('reject.txt','utf8').split(/\r?\n/).filter(Boolean);console.log('match miss',m.filter(l=>!r.test(l)).length,'reject hit',j.filter(l=>r.test(l)).length)" 'PATTERN'
   ```
   Target: `match miss 0 reject hit 0`. Print a few failures to refine.
- ⚠ Strip `\r` (Windows line endings) before testing.
- ⚠ Without `^…$` a pattern can match a substring and overmatch.
- ⚠ Data is per-student: use YOUR files.

## C. Caesar / shift ciphers ("Cipher Trail")
- Decode = shift BACK: `chr((ord(c) - base - shift) % 26 + base)` with `base = 'A'` or `'a'`.
- ⚠ **Preserve case**: the table mixes upper and lower case. Check whether the expected word should keep the case as shown (default: keep it).
- ⚠ Shifts can be ≥ 26 or negative, so always use `% 26`.
- ⚠ Use the order in the table (position column), not the alphabet.
- Re-read the worked example ("shift=3 means A→D") to confirm the direction before decoding.

## D. Layered encoding (multiple reversible transforms, secret order)
1. Find the encoded string: it may be in the question HTML, a `data-` attribute, JS, or a network response, not in the visible text (see `roe-page-hacking`).
2. Candidate layers: base64 / base64url / base32 / hex / URL-encoding, reverse, ROT13/ROTn/Caesar, Atbash, XOR with a single byte key, character interleaving/swap, zlib/gzip.
3. Search breadth-first: at each step try every inverse transform; keep results that are still "valid" (decodable, printable) and score them. Stop when the result looks like the expected value.
4. Use the hint. "I am the first thing you gave us… every locked door opened because of me" → the plaintext is likely your **login identity (email)**. Knowing the plaintext lets you check each candidate chain quickly (known-plaintext).
5. Answer format follows the placeholder exactly, e.g. `{"decoded":"…"}` with an optional `"order"`. If the placeholder shows `decoded|ABCDE`, ask whether the order letters belong inside the string.

## E. LSB steganography (pixel JSON / PNG → hidden message)
- Bits: for each pixel in **row-major** order (row by row, left→right), take `R&1, G&1, B&1` in the stated channel order. Concatenate, cut into 8-bit chunks **MSB-first**, `chr(int(chunk,2))`, and keep the first *N* chars (the stated message length, e.g. 16).
- ⚠ Inspect the JSON shape first: `[[ [r,g,b], ...row ], ...]` vs a flat list vs `{"pixels":[{"x","y","r","g","b"}]}`. If it is x/y keyed, sort by `(y, x)`. If it is "width/height + flat list", index = `y*W + x`.
- ⚠ 10×10×3 = 300 bits → 37 chars. Only the first `8*N` bits are the message; the rest is noise.
- ⚠ The expected message is often a hex string (`[0-9a-f]{16}`). If the output isn't clean hex/ASCII, try LSB-first bit order, a channel order like BGR, or column-major order, and report which order gives the clean result.
- PNG input: `Image.open(p).convert('RGB')`. Never use JPEG (lossy compression destroys the LSBs).

## Output
The answer in one code block, plus a verification table (examples reproduced / match-reject counts / decode chain). Remind the user to press **Check**.
