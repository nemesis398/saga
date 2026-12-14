# saga

You name a topic, and Claude researches it, checks every claim against two sources, and writes an [Obsidian](https://obsidian.md) note with a diagram. A skill for [Claude Code](https://claude.com/claude-code).

![A topic map of DNS resolution: the parts of the topic and how they connect, each one opens its own detail](examples/map/map.webp)

## Why

An answer in a chat is gone the next time you need it, and nobody can tell which half of it was guessed. A note stays. It names its sources, says which claim has only one, and carries the date of every version and price.

The name is Sága's, the Norse goddess who tells Odin what she knows.

## An example

The topic is "How DNS resolution works". This is the [note](examples/explainer/how-dns-resolution-works.md), a page that [explains it](examples/explainer/dns-resolution.html), and a [map](examples/map/dns-resolution-map.html) to click through, which is the picture above.

## What it does

- **Asks only what the topic leaves open**: the area, the scope or the
  reader, one question at a time, and none when the request already answers it.
- **Checks before it writes.** Every substantive claim rests on two
  independent sources read in the same session, named in the sentence with
  their date. A single-sourced claim says so. Versions, prices and limits
  carry the date they were checked against.
- **Writes in the area's shape and language**, from the area's template when
  there is one, and upgrades an existing note instead of writing a second
  one. Note types that something else reads, such as a reference note a
  script parses, keep their shape.
- **Hands decisions on.** A question that picks between options goes to the
  vault's decision role, and the topic note names it as open.
- **Draws one diagram per topic** with the
  [diagram](https://github.com/nemesis398/diagram) skill, in the area's
  design profile, rendered and looked at before it is embedded. A work
  profile can come from a private plugin.
- **Builds a deck on request** through the deck skill the config names for
  the profile, starting from the note's presentation section.
- **Builds an explainer page on request**: one self-contained HTML file from
  the finished note, figure first, checked at phone and desktop width. See
  [examples/explainer](examples/explainer). The page is filed in the vault
  and never published as an artifact.
- **Builds a topic map, with the `map` skill.** On claude.ai, a chat reads one
  note through the vault connector and builds a click-through artifact from it:
  an overview that shows the parts of the topic and how they connect, and a
  detail for every part that leads on to the parts it links to. The map is for
  learning the topic: Claude explains in its own words and adds background, and
  nothing in it contradicts the note. It works by touch and keyboard, and the
  chat says what it checked and that 390 px is not measured. See
  [examples/map](examples/map).
- **Checks images and text for names.** Customer names, mail addresses, host
  names, IP addresses, URLs and credentials stop an upload, and the skill
  asks you to crop or black them out.

## Install

In Claude Code, add the repository as a marketplace and install the plugin:

```text
/plugin marketplace add nemesis398/saga
/plugin install saga@saga
```

The skill is plain text and needs no runtime. Diagrams need the `diagram`
plugin. On claude.ai it works through a vault connector that can read and
write notes; images need the connector's upload tool.

## Configuration

The skill reads one JSON file in your vault, `AI/vault-roles.json` by
default, or a path the vault's own instructions name. The file is shared
between vault roles: `areas` describes your vault, and each role has its own
key. [config.example.json](config.example.json) shows every key. Keep dot
names out of the path: a vault connector that refuses dot files cannot read
`.vault-roles.json`.

| Key | Meaning |
| --- | --- |
| `areas.<name>.folder` | the area's folder, relative to the vault root |
| `areas.<name>.language` | `de` or `en`, the language of the area's notes |
| `areas.<name>.shape` | a sentence on how the area's notes look |
| `saga.areas` | the areas the skill may write to, a subset of `areas` |
| `saga.design.<area>` | the design profile for the area's diagrams and decks, such as `catppuccin` |
| `saga.templates.<area>` | optional: a template note for a topic in that area |
| `saga.noteType` | the `type` property of a topic note, `concept` by default |
| `saga.keepTypes` | note types the skill never reshapes |
| `saga.diagrams` | the folder for diagrams |
| `saga.attachments` | the folder for images; `{area}` stands for the area's name |
| `saga.provenance` | optional: the frontmatter key that gets `saga/<date>` |
| `saga.decisions` | optional: the role or skill that writes decision notes |
| `saga.explainers` | optional: the folder for explainer pages, relative to the vault root |
| `saga.decks.<profile>` | optional: the skill that builds a deck in that profile |
| `saga.check` | optional: a command that checks the vault |

When the file cannot be read, the skill names the path it tried and asks
where the config lives. Without `areas` or `saga` in it, the skill stops and
names the missing key.

## License

MIT, see [LICENSE](LICENSE).
