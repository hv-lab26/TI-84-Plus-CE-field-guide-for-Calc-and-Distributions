# TI-84 Plus CE Field Guide: Calculus 2 and Statistics

LaTeX source for a 72-page field guide, with the compiled PDF (`main.pdf`).

## Compile

- **Overleaf:** New Project > Upload Project, choose the zip. The compiler is pdfLaTeX (the default). Press Recompile.
- **Locally:** `pdflatex main.tex` three times (contents, cross-references and long tables need the extra passes),
  or `latexmk -pdf main.tex`.

Only standard TeX Live packages are used (tcolorbox, listings, tikz, tabularx, longtable, booktabs, mathpazo, helvet).
No shell-escape is needed; code is typeset with `listings`, not `minted`.

## Layout

| Path | Contents |
|---|---|
| `main.tex` | Document skeleton: one `\input` per section |
| `preamble.tex` | Packages, colours, key and menu macros, boxes, screen-image macros |
| `sections/00-front.tex` to `07-exam.tex` | Front matter and Sections 1 to 7 |
| `sections/A-*.tex` to `H-sources.tex` | Appendices A to G and the list of sources |
| `sections/listings/*.txt` | Program listings as printed (ASCII stand-ins for calculator symbols) |
| `sections/G-index.tex` | Index of screen images, generated from the `\shot` entries |
| `figures/*.png` | 155 calculator screens, 320x240 enlarged three times |
| `programs/*.8xp`, `programs/*.txt` | The five TI-BASIC programs as calculator files and as plain text |
| `python/*.py` | The four TI-Python scripts |

## Editing

- Keys: `\key{STAT}`, `\snd{LIST}` (2nd), `\alp{F2}` (alpha), arrows `\ku \kd \kl \kr`, `\kenter`.
- Menu item `\mi{8:LinReg(a+bx)}`, menu tab `\tab{CALC}`, screen text `\scrtext{...}`, typed text `\typ{...}`.
- Numbered workflow: `\begin{workflow}[label=wf:name]{Title} \begin{steps} \item ... \end{steps} \see{...} \end{workflow}`.
- Boxes: `trap`, `tip`, `writeit`, `course`; two-column `\dothis{do}{not}` and `\fastsafe{fast}{safe}`.
- Screens: `\begin{screens}{caption} \shot{file}{text} \shotsep \shot{file}{text} \end{screens}`.

## Replacing a screen

Save your own capture (TI Connect CE screen capture, or any 4:3 image) in `figures/` under the same file name and
recompile. A missing file prints a labelled placeholder instead of stopping the build. Appendix G lists every file and
the section that explains how to produce it.

## What was checked, and what was not

- Every screen image and every calculator result quoted to full precision came from the TI-84 Plus CE emulator at
  ti84calc.com (an OS 5 build dated 2021). Menu numbers can differ on other OS versions.
- The five TI-BASIC programs were typed and run on that emulator. The `.8xp` files were built from the same listings with
  the `tivars` library and checked by decoding them back to text. They have not been loaded onto a handheld. If one
  fails to transfer, type it from the listing.
- The Python scripts were run on a computer with stand-in modules for `ti_system` and `ti_plotlib`, not on a calculator.
- Press-to-Test could not be reproduced on the emulator; that part follows TI's documentation.
- Exam rules were read in December 2026 and are listed with their sources at the end of the PDF. Check the current rules.
