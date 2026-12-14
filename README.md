# Minimum Vertex Cover: Fast Exact Graph Kernel

![Competition](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)
![Rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Anuelss/makefun-minimum-vertex-cover-20261214/rank.svg)
![Reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Anuelss/makefun-minimum-vertex-cover-20261214/reward.svg)

Entry for the [make.fun](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) bounty
"Minimum Vertex Cover: Fast Exact Graph Kernel".

`main.py` (pure Python standard library) reads a batch of undirected
graphs (up to 64 graphs, up to 40 vertices each) from
`$MAKEFUN_INPUT_DIR/<id>.in` (falling back to `/input/<id>.in`) and
writes the exact minimum vertex cover size of each graph, one integer
per line, to the matching `.out` file in the output directory.

Algorithm: minimum vertex cover = N - maximum independent set. Each
graph is split into connected components; isolated and leaf vertices
are reduced directly; the remaining core is solved exactly as a
maximum clique on the complement graph with bitmask branch and bound
and a greedy-colouring (clique-cover) upper bound, seeded by a greedy
clique lower bound. Exact optimal sizes only; least CPU wins.

## License

MIT — see [LICENSE](LICENSE).
