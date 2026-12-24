The sharp maximum in Guo and Zhang's question on the unnormalized Laplacian gap
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

In the extracted directory, build with Tectonic 0.17.0.

    tectonic note.tex

Alternatively run pdflatex note.tex twice. The bibliography is in note.tex.

Theorem 1 and Corollaries 2 and 3 have written proofs. The Lean source linked
in Section 4 proves the order-five comparison with the cyclic attachments
in GuoZhangLaplacianGapRefutation.result. The clique and two-star
constructions use different graphs.

For nine finite checks use Python 3.9 or later with assertions enabled
and SymPy (tested with 1.14.0).

    python3 check.py

The program constructs the integer Laplacians. A simple zero root of
the characteristic polynomial checks connectedness. For each competitor
the program checks an endpoint by substitution and excludes interior
roots by Descartes' rule applied to the shifted polynomial in both
directions. The count is exact since all roots are real. For the cyclic
plane it checks both incidence Gram matrices and the full polynomial.
The two-star examples split the joining edges as evenly as possible.

Expected output

Clique and star: 14 vertices, 21 edges, mean 3, gap 2
Clique and star: 26 vertices, 52 edges, mean 4, gap 3
Clique and star: 42 vertices, 105 edges, mean 5, gap 4
Clique and star: 62 vertices, 186 edges, mean 6, gap 5
Two stars: 26 vertices, 52 edges, mean 4, gap 2
Two stars: 42 vertices, 105 edges, mean 5, gap 4
Two stars: 62 vertices, 186 edges, mean 6, gap 5
Order-five plane: 62 vertices, 186 edges, mean 6, gap sqrt(5)
Cyclic attachments: 62 vertices, 186 edges, mean 6, gap 3
