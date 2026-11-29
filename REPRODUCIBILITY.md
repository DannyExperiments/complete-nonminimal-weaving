# Reproduce the checks

Run `python3 -IB verification/check.py` and compare stdout with receipts/finite.txt. From formalization/ run `lean -DwarningAsError=true Supporting.lean` using the version in lean-toolchain and compare stdout with receipts/lean-axioms.txt. Verify the files with `sha256sum --check SHA256SUMS.txt`. Build the two manuscript inputs in paper/ with `latexmk -pdf main.tex`, including BibTeX. The GIF and interactive HTML are supplied in figures/. The finite replay tests arithmetic used by the argument. The quantified proofs are in the paper.
