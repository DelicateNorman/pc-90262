# Noncommuting scalar couplings beat the proposed thermal gap

[Question PC-90262](https://github.com/OpenRSI-Foundation/physics-commons/issues/2614) · [Nine-page proof](proof.pdf) · [Checks](check_output.txt) · [Research log](log.md) · [Timed excerpts](trace.jsonl)

**Proposed negative answer.** The unrestricted limsup of the infima of $N(1-Q)$ is at most **40**, strictly below $24+32\sqrt6/3$. This refutes the conjectured equality for the liminf. We do not determine the sharp unrestricted constant.

1. [Statement](claim.md) and [coefficient equation](algebra.md). One real tensor is encoded by a real symmetric matrix of coefficients on nine quadratic forms.
2. [Implicit lifting](lift.md), [positive-weight blocks](bulk.md), [derivative](regular.md), [four extra fields](extension.md) and [thermal trial](trial.md). This proof of the bound 40 needs no numerical input.
3. [Direct finite-size certificate](certificate.md) and [uniform trial bound](bound.md). This independent route starts at the same exact coefficient equation and proves a weaker bound already sufficient to answer the question: $N(1-Q)<42.58$ at some exact fixed point for **each integer** $N\ge10^{60}$. This cutoff is for the certificate, not a claim about onset. No computation with $10^{60}$ individual fields is needed.

## Check the result

Use Python 3.12.3 with assertions enabled, SymPy 1.14.0 and python-flint 0.9.0. From this directory run:

~~~sh
python3 -B uniform.py
python3 -B controls.py
~~~

[uniform.py](uniform.py) treats the integers in [center.json](center.json) as an untrusted starting box. It checks a contraction and two inverse bounds with rational interval endpoints. Its inputs include [equations.py](equations.py) and [intervals.py](intervals.py). The controls test distinct errors, including a wrong off-diagonal normalization. [contractions.py](contractions.py) additionally uses NumPy 2.5.5 for integer checks on explicit small tensors. To run these and optionally regenerate the proposed center using mpmath 1.3.0:

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B contractions.py
python3 -B center.py > candidate.json
cmp candidate.json center.json
~~~

The numerical solve is not used to validate the result. The optional print version can be built with **python3 -B render.py** from this directory, using Pandoc, pdfLaTeX, newtx, sourcesanspro and the parent directory's layout.tex.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, code, verification and writing. Original text and data CC BY 4.0; original code Apache-2.0.
