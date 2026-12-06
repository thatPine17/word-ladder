# word-ladder

Find the shortest ladder between two words, changing one letter at a time,
where every intermediate step must be a valid word.

Example (Scrabble SOWPODS dictionary):

```text
house -> hoise -> poise -> prise -> prose -> pross -> prows -> brows -> brown
```

## Running it

```bash
python main.py
```

Pick a dictionary source, pick a solver, then enter word pairs. Both words must
be the same length. Enter `-1` to quit. Queries run in a loop (batch mode), so
you can solve many ladders in one session which is also how the precomputed
neighbour map gets amortized.

Input is validated and reported clearly:

- `X is not a word!`: the input isn't in the dictionary
- `X is an orphan!`: a valid word with zero neighbours (e.g. `sushi`), so it
  can never ladder to anything
- `not found!`: both words are connected, but no ladder exists between them

## How it's organized

- `dictionary.py`: `load_words(source_path)` loads a word file into
  `{length: {words}}`.
- `bfs.py`: the shared breadth-first search. It takes a neighbour function, so
  the search is independent of how neighbours are computed. First visit =
  shortest path; parent tracking reconstructs it.
- `naive.py`: neighbours by generate-and-check (try 26 × L candidates,
  membership-test). No setup cost.
- `precompute.py`: neighbours via a precomputed wildcard-pattern map
  (`c*t -> {cat, cot, ...}`), built once per length in memory.
- `disk.py`: persists the pattern map to `data/{source}_pattern_maps.pkl` so
  it survives restarts.
- `main.py`: interactive CLI: source choice, solver choice, batch queries,
  validation, orphan detection.

All three solvers expose the same `find_ladder(start, end, data)` shape, so
they can be compared head-to-head from the menu.

## Dictionaries

- `unix_words`: the system `/usr/share/dict/words`. Large but noisy (proper
  nouns, abbreviations, junk like `caa`).
- `sowpods`: Collins Scrabble Words (international English, ~267,750 words),
  read from `data/sowpods.txt`. Download from
  [wordgamedictionary.com](https://www.wordgamedictionary.com/sowpods/download/sowpods.txt)
  and save it as `data/sowpods.txt`. Any one-word-per-line list works under
  that name.

## Findings

- BFS guarantees the shortest ladder: the first time a word is visited is via
  a shortest route.
- Precomputing is several times faster per query, but only when the build is
  amortized over many queries in one session. For a one-shot run, naive is as
  fast or faster (no setup cost to amortize).
- Disk-caching the map is slower than rebuilding it (the pickle round-trip
  costs more than the build).

## Known drawbacks

- The unix option needs `/usr/share/dict/words` on your system.
