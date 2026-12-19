# Word index

Pick a letter and use **Find** in your browser. For a definition or a
phrase such as [architectural afterlife](glossary.md#architectural-afterlife),
start with the [glossary](glossary.md).

[A](words/a-b.md#a) · [B](words/a-b.md#b) ·
[C](words/c-d.md#c) · [D](words/c-d.md#d) ·
[E](words/e-g.md#e) · [F](words/e-g.md#f) · [G](words/e-g.md#g) ·
[H](words/h-l.md#h) · [I](words/h-l.md#i) · [J](words/h-l.md#j) ·
[K](words/h-l.md#k) · [L](words/h-l.md#l) ·
[M](words/m-o.md#m) · [N](words/m-o.md#n) · [O](words/m-o.md#o) ·
[P](words/p-r.md#p) · [Q](words/p-r.md#q) · [R](words/p-r.md#r) ·
[S](words/s-t.md#s) · [T](words/s-t.md#t) ·
[U](words/u-z.md#u) · [V](words/u-z.md#v) · [W](words/u-z.md#w) ·
[X](words/u-z.md#x) · [Y](words/u-z.md#y) · [Z](words/u-z.md#z) ·
[Other initials](words/other.md#other)

**[Source counts and excluded words](words/sources.md)** ·
[Research record](README.md) · [Why index the whole repository?](decisions/0008-repository-vocabulary.md)

## Read a row

**Uses** counts occurrences, including repeats on the same line.
Each link leads to a source. A link marked **×2** accounts for two
occurrences there. The total includes the **Bibliography** and **Archive**
columns. The latter points to historical material, including superseded
instructions. A word in a search query, test or draft can be indexed
without the project adopting it.

| Try | What to look for |
|---|---|
| [gens and gentes](words/e-g.md#g) | [C018](concepts/C018-gentes.md) uses the plural twice: in the title and in the researcher's answer. The [old handoff](archive/handoff.md) has two more. The singular has its own row. |
| [echo](words/e-g.md#e) | Follow the glossary to [environmental echo](glossary.md#environmental-echo), then check what [C004](concepts/C004-environmental-reconstruction.md) proposes. |
| [parasite-lay-egg](words/p-r.md#p) | Jump to the NetLogo procedure and compare the [placement test](../tests/placement-trace.md). |
| [Šulc](words/s-t.md#s) | A name in one bibliography entry is enough to qualify. Accents stay in the spelling. |

A link opens the section or line of the first use in a file, with
preference for a matching glossary heading or NetLogo procedure definition.
Short labels such as `C004` identify records. A directory name ending in
`/` links to that directory's README.

## Find every passage

From the repository root, with Git and Python 3.9 or later:

```powershell
python scripts/build-index.py --find gentes
python scripts/build-index.py --find "a transgenerational journey"
python scripts/build-index.py --find parasite-lay-egg
```

The lookup prints paths, line numbers, source text and a total. It matches
consecutive words in order, including grammatical words, across wrapped
lines but not across a blank line. It uses the staged text, just like the
tables. On a clean checkout this is the checked-out revision.

## Counting rules

- Count every form containing a letter, even once. Normalize Unicode to
  NFC and fold case. For example, `RQ010` appears under `rq010`. Keep
  accents, plurals and possessives distinct. Group by the base initial
  where decomposable. Digit-led forms such as `32-bit` go under **Other**.
- Keep internal apostrophes, hyphens and underscores. Treat curly apostrophes
  as straight and joiners such as the en dash in *class–instance* as a
  hyphen. Ignore outer punctuation, including the `?` in a reporter name.
  `egg` and `parasite-lay-egg` are separate entries. No stemming or
  automatic synonym expansion is applied.
- Omit the [listed grammatical words](words/sources.md), numbers without
  letters and revision-like strings of 7–64 hexadecimal characters with
  digits. The exclusions apply across sources, so use `--find` for a
  variable such as `a` that shares a spelling with a grammatical word.

## Source coverage

The [inventory](words/sources.md) lists each staged source. This navigation
page and the generated `research/words/` directory are excluded.

| Sources | Text counted |
|---|---|
| Markdown (`.md`) | Headings, quotations, tables, visible link labels, commands and examples. Skip inline link destinations and fence markers. |
| BibTeX (`.bib`) and citation metadata (`.cff`) | Bibliographic text such as names, titles and venues. Use one braced BibTeX field per line. Skip keys, locators such as DOIs and page numbers, and citation field names. |
| NetLogo and BehaviorSpace (`.nlogox`, `.xml`) | Element text, experiment names, widget variables, displays, axes and tick labels. A name in both a display and a variable counts twice. Drawing coordinates and XML tags are ignored. |
| NetLogo includes, tests and tools (`.nls`, `.java`, `.ps1`, `.py`) | Source vocabulary including identifiers, comments, examples and string contents. These are textual occurrences, not execution counts. |

HTTP and HTTPS URLs are skipped. Other file types, untracked files and
Git history are outside this snapshot. To update it, follow the
[staging instructions](../CONTRIBUTING.md#make-each-commit-reviewable).
See [verification](../tests/README.md#word-index) for the independent checks.
