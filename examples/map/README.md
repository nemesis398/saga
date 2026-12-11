# Example: a topic map

`dns-resolution-map.html` is the map the `map` skill builds from the sample
note [how-dns-resolution-works.md](../explainer/how-dns-resolution-works.md).
The note is not copied here: the map is built from it, by following
[skills/map/SKILL.md](../../skills/map/SKILL.md), in the Catppuccin Mocha
palette.

Open the file in a browser. The overview shows eight parts and how they
connect: numbers give the order of a lookup, dashed arrows carry the answer
back, dotted lines lead to the cache. Every part opens its detail by click,
tap, Enter or Space; the detail leads on to the parts it links to, and
Escape or the back button returns to the map.

The sample note has the TLDR as its center, the six steps of "How it fits
together" spread over the resolver and server nodes, and "Things to know" in
the nodes for the cache and the authoritative server. The sources sit with
the center, because the note gives them for the topic as a whole.

Check the layout at both widths with the script of the `saga` skill:

```text
python3 skills/saga/scripts/render.py examples/map/dns-resolution-map.html OUTDIR
```
