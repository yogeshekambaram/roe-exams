---
name: roe-formula-puzzle
description: Deduce a hidden operator formula from worked examples (Op(A,B)=Output) and compute the target row, as in the TDS ROE "AI Tutor Challenge". Use when given example rows of a fictional operator and asked for the missing output.
---

# Hidden formula deduction

## Steps
1. Put the example rows into Python as `[(A, B, out), ...]`.
2. Test the candidate families by brute force, checking each against ALL rows:
   - linear `p*A + q*B + r`
   - quadratic `p*A**2 + q*B + r`, `p*A + q*B**2 + r`, `p*A**2 + q*B**2 + r`
   - shifted product `(A + p) * (B + q) + r`, `p*A*B + r`
   - XOR-based `(A ^ B) * p + q`, `(A ^ B) + p*A`, etc.
   - also try `|A-B|`, `A % B`, `max/min` if nothing fits
   For linear families use `numpy.linalg.lstsq` and check the residuals are exactly 0 with integer coefficients. Otherwise loop over small integer coefficients (-20..20).
3. Check symmetry: does swapping A and B change the output? That rules families in or out.
4. Accept a formula only if it reproduces EVERY example exactly. If several fit, report all of them and ask which one the tutor confirms.
5. Compute the target output with code and show the formula, the verification table and the answer.

## Using the tutor (700-character limit)
Draft a short message stating the hypothesis and coefficients, e.g. "I think ZOK(A,B) = 3*A^2 - 2*B + 1; it matches all 5 rows. Correct?" Do not ask the tutor for the final number.

Scoring is all-or-nothing, so double-check the target row's A and B values from the page before answering.
