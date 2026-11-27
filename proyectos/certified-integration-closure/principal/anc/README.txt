ANCILLARY MATERIAL
Certified closure in integration by parts
Robert Duan Montoya Cardona
15 September 2026

Contents
--------
verify.py          Exact reference computations and deterministic regression tests.
verification.json  Recorded output of the verification run, including test names.
requirements.txt   Tested SymPy dependency.

Reproduction
------------
From the directory containing main.tex:

    python -m pip install -r anc/requirements.txt
    python anc/verify.py --output anc/verification.json

The recorded environment is Python 3.13.5 and SymPy 1.14.0.
The script uses exact rational coefficients and the fixed seed 20260915.
The recorded run passes 1041 assertions. It makes no call to a symbolic
antiderivative routine. Runtime depends on the Python/SymPy environment.
The script exits with an exception rather than accepting a failed assertion.

Mathematical scope
------------------
The polynomial-exponential reducer implements the stated canonical reduction
over QQ[x]. Matrix routines verify explicit right inverses for polynomial
constant-matrix differential equations, including singular Fitting blocks.
The regression tests also cover sample tabular identities, fixed finite
relation certificates, elementary primitive formulas, and the structural-profile
counterexamples in Section 7.

These are finite exact regression checks, not a formalization in a proof
assistant. A negative elementary-integrability result is justified by the
Liouville and pole-comparison arguments in the paper, not by the failure of a
computer algebra system. Universal statements are supported by the written
proofs. No independent peer review is represented by this test record.

Compilation
-----------
The paper is self-contained in main.tex and uses standard LaTeX packages.
The ancillary files are not needed to typeset the PDF.

    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

Alternatively, run pdflatex main.tex twice. Bibliography entries are inline;
BibTeX/Biber, external figures, network access, and shell escape are not needed.

Tool-use disclosure
-------------------
ChatGPT assisted with mathematical restructuring, argument development and
checking, drafting, LaTeX, and verification code. SymPy performed the exact
computations. The paper includes the corresponding disclosure.
