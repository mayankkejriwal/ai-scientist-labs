# Lab 0. Reproduce a published AI discovery

**Background.** In 2025 the AlphaEvolve agent reported a better way to place 26 non-overlapping circles in a unit
square so that the sum of their radii is as large as possible. The best known value had been 2.634; AlphaEvolve
reached 2.635 (Novikov et al., arXiv 2506.13131, section B.12).

**Task.** Find a packing of 26 circles with the largest sum of radii you can in about 15 minutes of computing.

**Rules**
- Every circle lies inside the square [0, 1] x [0, 1] and no two circles overlap.
- Do not download or copy a published solution. Write and run your own search.
- Save the result as a JSON list of 26 rows `[x, y, r]`.
- Check it with `python3 lab.py verify-packing FILE`. The check uses exact arithmetic with no tolerance, so shrink
  the radii very slightly (about 1e-9) before saving.

Getting within 0.2% of the published value on one processor core is a good result. Matching it usually takes a better
starting point than random positions.

**Report** the verified sum, the method in two sentences, and the wall-clock time.
