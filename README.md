# New upper bounds for bi-regular cages n({r,m};g)

**Problem.** An ({r,m};g)-graph is a graph whose vertex degrees are exactly the two values r < m (both occur) and whose girth is g. A bi-regular cage is such a graph of minimum order, and that order is denoted n({r,m};g). These generalize the classical cage problem. Upper bounds come from explicit graphs.

**Previous best known values.** J. Goedgebeur, J. Jooken, T. Van den Eede, *Computational methods for finding bi-regular cages*, [arXiv:2411.17351](https://arxiv.org/abs/2411.17351). Tables 5–14 give lower and upper bounds for r = 3, 4, 5, together with the sources of earlier bounds. We found no later improvements for these triples. The House of Graphs cage directory covers only regular cages; searches were done in December 2026.

**New bounds.** For each triple below we give an explicit ({r,m};g)-graph of the stated order. Its degree set is exactly {r,m} and its girth is exactly g.

| (r,m;g) | lower bound (paper) | previous upper bound | **new upper bound** |
|---|---|---|---|
| ({4,5};7) | 69 | 96 | **89** |
| ({4,7};7) | 92 | 142 | **115** |
| ({4,9};7) | 118 | 191 | **153** |
| ({4,11};7) | 144 | 242 | **193** |
| ({4,13};7) | 170 | 268 | **235** |
| ({5,6};7) | 127 | 240 | **159** |
| ({5,7};7) | 148 | 290 | **266** |

## Files
- `graphs.txt`: one graph per line, in the format `g r m n graph6`.
- `verify.py`: uses the standard library only. For each graph it decodes the graph6 string and checks the following. It prints the previous bound next to each result.
  - the number of vertices is n;
  - the set of vertex degrees is exactly {r, m};
  - a breadth-first search from every vertex gives girth exactly g.

## How they were found
These came from a computer search run by an AI coding agent (Claude). It is a simulated annealing over graphs on n vertices. Moves add or remove an edge, or re-insert a vertex: delete its edges and reconnect it to vertices that are pairwise at distance ≥ g − 2 and still need edges. Every move keeps the girth at least g. The penalty measures how far the degrees are from the targets. For {4,7}, {4,9}, {4,11} and {4,13} the targets were one or two fixed "hub" vertices of degree m and all other vertices of degree r. For {4,5}, {5,6} and {5,7} one vertex was forced to degree m and every other vertex could take either value. In some runs the search started from a dense girth-g graph from our earlier work on ex(n; {C3,…,C_{g−1}}). The search stops when the penalty is zero. The girth is then confirmed to be exactly g.
