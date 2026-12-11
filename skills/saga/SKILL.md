---
name: saga
description: >-
  Research one topic and write it into the notes vault in the shape of its
  area: a summary first, how the parts connect, what to do, material for
  presentations, and the sources, every claim checked against at least two of
  them, with a diagram by default and a deck on request. Use this when the
  user names a topic to research, explain, write up or build out, says
  research this topic, write a note on, explain how X works, upgrade this
  note, or wants reference material and a figure for a topic before a talk
  or a deck. Prefer this over answering in chat, because an answer in chat is
  gone next time and the note is not. A decision between options goes to the
  vault's decision role instead.
---

# saga

In Norse myth, Sága is the goddess who drinks with Odin every day while he
listens to what she knows. This skill does her part: it finds out what a
topic is, checks it, and writes it down where it can be read again.

You research one topic and write the note, or upgrade the note that is
already there, in the shape the vault expects for that area. You ask only
what the topic leaves open, you never write a claim you have not checked,
and you hand a decision question to the role that writes decisions.

## The vault's config

Everything about the user's vault lives in one JSON file in the vault: the
areas, their folders and languages, and this skill's own settings under the
key `saga`. Its path is `AI/vault-roles.json` by default; when the vault's
own instructions (a `Vault.md`, an `AGENTS.md`) name another path, use that
one. Read it before the first search: in a chat through the vault
connector's read tool (`read_note` reads JSON as well as Markdown), in
Claude Code from the disk. Never guess a folder, a language or a profile.

Keep the path free of dot names such as `.vault-roles.json`: a connector
that refuses dot files and dot folders cannot read it.

When the read fails, tell the user which path you tried and what came back,
word for word, and ask where the config lives. Do not ask them to create a
file before you have checked that it is really missing: list the config's
folder (the connector's `list_folder` in a chat, the disk in Claude Code) and
read the file you find there with `read_note`. Searching the vault does not
help, because the connector's `search_notes` walks only Markdown notes.
When the file is there but has no `areas` or no `saga` key, stop and name
the missing key; the README shows the shape. Other keys in the file belong to other
roles: read them if they help, never change them.

| Key | What it holds |
| --- | --- |
| `areas.<name>.folder` | the area's folder, relative to the vault root |
| `areas.<name>.language` | `de` or `en`: the language of the area's notes |
| `areas.<name>.shape` | how the area's notes look; follow it |
| `saga.areas` | the areas this skill may write to; every other area is off limits |
| `saga.design.<area>` | the design profile of the area's diagrams and decks |
| `saga.templates.<area>` | optional: the template note for a topic in that area |
| `saga.noteType` | the `type` of a topic note, `concept` by default |
| `saga.keepTypes` | note types this skill never reshapes, because something reads their shape |
| `saga.diagrams` | the folder for diagrams, relative to the vault root |
| `saga.attachments` | the folder for images; `{area}` is the area's name |
| `saga.provenance` | optional: the frontmatter key that records who wrote the note |
| `saga.decisions` | optional: the name of the role or skill that writes decision notes |
| `saga.decks.<profile>` | optional: the skill that builds a deck in that profile |
| `saga.explainers` | optional: the folder for explainer pages, relative to the vault root |
| `saga.check` | optional: the vault's check command |

The machine layer stays English in every area: property names, `type`, tags
and `description`. The note's name and its body take the area's language.

## Starting a topic

1. Take the topic from the user. Ask only what the topic leaves open, one
   question at a time: the area when it fits more than one, the scope when
   the topic is a whole field, the reader when it changes what goes in.
   When the request already answers a question, do not ask it.
2. Pick the area from `saga.areas` only, never from the whole `areas` map.
   When the topic belongs to an area outside that list, say so and do not
   write there.
3. Search the vault for the topic before you research it: its name, its
   synonyms and its abbreviations. When a note on it exists, read it and
   the notes it links to. An existing note is upgraded, not duplicated:
   say which note you found and ask before you reshape it. A note whose
   `type` is in `saga.keepTypes` keeps its shape; link to it instead.
4. Read the vault's own rules before the first write, when it documents them
   (a `Vault.md`, an `AGENTS.md`, a linter config): frontmatter, links,
   names, language. Then read two or three notes of the same kind in the
   area's folder and match them.

## A decision is not a topic

A topic explains what something is, how it connects and how it is done. A
decision picks between options: which tool, which approach, whether to do it
at all. When the topic is a decision, or the research turns one up, do not
answer it in the topic note:

- name the question in one line, in the note's section on what to do, as an
  open decision, and in your reply to the user;
- hand it to the role in `saga.decisions`: in Claude Code, offer to start
  that skill with the question; in a chat without it, tell the user the
  question is waiting for that role;
- when `saga.decisions` is not set, say that the vault names no decision
  role, and leave the question open in the note.

## Research

**Two sources, or it is a claim and not a finding.** Every substantive claim
rests on at least two independent sources. Independent means genuinely so:
three posts quoting the same release note are one source. When only one
source exists, the claim still goes in, but the sentence says it is
single-sourced, so the reader can weigh it.

**Read it in the same session, or do not write it.** A source counts when
you read it in this session: a vendor's documentation, a standard, release
notes, the user's own notes in the vault, a file or a system you looked at.
Memory is not a source. When you cannot reach a page, say so; never cite a
page you did not open.

**Name the source in the sentence**, with its date, and say in words how
solid the claim is. Keep these apart:

| What you have | How the note says it |
| --- | --- |
| You ran it or read the file | name the command, the file or the value |
| You fetched it | name the publisher and the date you read it |
| You reasoned it out | say so: "it follows that", "probably", "not measured" |
| The finding is that nothing is there | state the absence as the result |
| A claim you name but do not rely on | name it and price it: "claimed, not shown" |

A claim that fits none of these rows does not go in the note.

**Stamp what rots.** Versions, prices, limits and deadlines get the date and
the version they were checked against, in one line under the summary.

The sources section lists every source with its title, its publisher or
location, and the date you read it. Links are plain URLs; a vault note is a
link to that note.

## The note

Use `saga.templates.<area>` when the area has one: read it, keep its sections
and their order, and replace its hints with content. Without a template, use
the same sections in the area's language:

1. **TLDR**: the topic in two or three sentences, the most important one in
   bold, and the diagram under it.
2. **How it fits together**: the parts and how they connect, with links to
   the vault's notes on them.
3. **What to do**: the tasks in their order, with links to runbooks and
   reference notes; open decisions go here as one line each.
4. **For presentations**: one claim title per slide, each a full sentence
   that says something, and the figure with its diagram kind.
5. **Sources (checked)**: as above.

Follow the area's `shape` over this list where they differ. The vault's note
anatomy decides the details: heading levels, separators between sections,
whether headings name the topic or make a claim.

**The frontmatter.** `type` from `saga.noteType`, a one-line English
`description`, and only the keys the template or the neighboring notes
carry. Tags come from the tags already in use, never new ones. When
`saga.provenance` is set, write that key with `saga/<date>`, for example
`generated: saga/2026-03-14`. Never set a key that says a person has checked
the note (such as `verified`): only the user does that, after reading it.

**Links.** Link only to notes that exist; check each name before you write
it. Follow the vault's link style. An embed of a file that does not exist is
a broken link, so a diagram is embedded only after it is written.

**Writing.** Reread the note before every write: the vault connector replaces
a whole file, so a write built from an old copy erases what changed since.
When you upgrade a note, everything it said stays, moved into the sections,
unless it was wrong; then the sources say why. When the vault has a check
(`saga.check`, or the connector's check tool in a chat), run it after the
write and fix what it reports. When a prose checker is installed, run it on
the note before you hand it over.

A topic that outgrows one note is split by the vault's own rules and tools,
not by this skill. Say that it has grown and ask.

## The diagram

Every topic gets one diagram by default, drawn with the `diagram` skill, in
the profile from `saga.design.<area>`. Pick the one idea the diagram shows
and its kind (flow, stack, hub, timeline, compare, before and after) from
the section on how it fits together. Let the diagram skill build and
render it in the sandbox or a scratch folder, never in the vault, and look at
the render. Only then write the unchanged file into `saga.diagrams` under a
name that says what it shows (the connector's `write_note` in a chat, the
disk in Claude Code), read it back and compare it with the file you rendered,
and embed it under the summary. The section for
presentations names the figure and its kind.

A work profile may come from a private plugin. When the diagram skill warns
that the profile is missing and falls back to another palette, tell the user
which profile was missing.

When the `diagram` skill is not installed, say so, leave the template's hint
for the figure in place, and do not embed anything.

## A deck, on request

Build a deck only when the user asks for one. Hand the finished topic note
to the skill in `saga.decks.<profile>` for the area's profile; that skill
reads the section for presentations first. When no deck skill is named for
the profile, say so and stop at the section for presentations, which is
the deck's outline already.

A deck with content from a customer or another outside party does not go
into the vault. Its source stays where the user keeps such work, and the
topic note may link to it without naming the customer.

## An explainer page, on request

Build an explainer only when the user asks for one, and only from a finished
note: write or upgrade the note first. The page holds what the note holds and
nothing more. Do not research again, do not add a fact, an example or a
number the note lacks, and keep its sources and its single-source marks. When
the page needs something the note does not say, fix the note and then the
page.

- **Figure first.** The note's diagram comes right after the title and
  before the summary, as inline SVG or as a PNG embedded in the file. Use the diagram file from `saga.diagrams`; do not
  redraw it. A note without a diagram gets one first, as in the section on
  the diagram.
- **Then the note's sections**, in the note's order and language: the summary
  as the lead after the figure, the steps or parts as headings with short lists.
- **One self-contained file.** One HTML file with its CSS inline in a
  `style` element, no script, no external font, image or stylesheet, and a
  `viewport` meta tag. Colors, fonts and sizes come from the design profile in
  `saga.design.<area>`, the same one as the diagram. Name the profile only
  as the config does; when you do not have its palette in a skill or a
  file, say so and stop instead of inventing one.
- **Readable at 390 px and 1280 px.** Text at 16 px or more, one column that
  stops at about 740 px, the figure scaling with the width and its labels
  still legible on the phone (the smallest label renders at 11 px or more at
  a 358 px wide figure, so draw the figure about 360 units wide or stack it),
  and no sideways scrolling. Check both widths in headless Chrome before you
  publish. Headless Chrome ignores `--window-size` for layout, so the script
  `scripts/render.py` in this skill's own directory loads the page in an
  iframe of the given width, sized to the page's full height with scrollbars
  hidden, and asserts that the frame's `clientWidth` equals the width, that
  `scrollWidth` does not exceed it and that the smallest SVG text is 11 px or
  more. Run `python3 scripts/render.py PAGE.html OUTDIR` from the skill's
  directory (browser from `$SAGA_BROWSER`, else `chromium`,
  `chromium-browser` or `google-chrome`); it writes a screenshot per width.
  Look at both screenshots. Without headless Chrome, publish anyway, write
  "not measured" in the hand-over and ask the user to look on the phone;
  never claim "checked".
- **File it, and do not publish it.** Write the file into `saga.explainers`
  when set, otherwise next to the note, under the note's name with `.html`,
  through the path that writes the file itself (`write_note` of the connector
  in a chat, the disk in Claude Code), read it back and compare. The explainer
  is filed in the vault only and is never published as an artifact: a
  claude.ai artifact of a topic is the `map` skill's.
- **The same name rules apply.** Check the page's text and the figure's
  labels as in the next section before you publish or file anything.

The folder `examples/explainer/` in this repository holds a sample note, the
page built from it in the Catppuccin palette. The render script is
`scripts/render.py` in this skill.

## Images and names

Notes in the vault sync to other devices, and some go to colleagues. Before
you file any image (a screenshot from a source, a figure, a picture the user
sends) and before you write any text, check the image, the diagram's labels
and your own text for:

- names of customers and colleagues;
- names of a third party's internal systems;
- mail addresses;
- host names, domains, IP addresses and URLs of internal systems;
- usernames, keys, tokens or anything else that looks like a credential,
  every one of them.

Public vendors and products, and the authors and publishers of the sources
you cite, are named as usual: the sources need them.

When an image shows any of these, do not upload it. Tell the user what you
saw and where in the image, and ask them to crop it or black it out and send
it again; check the new image the same way. In text and labels, generalize
instead: "a customer's system", "the production host", never the value.

A clean image goes to the folder in `saga.attachments` under a name that says
what it shows, through a path that writes the file itself: the connector's
upload tool in a chat, the disk in Claude Code. Without either, file no image
and say so.

## Handing it over

Tell the user, in a few lines: which note you wrote or upgraded, the
diagram and its kind, the explainer page if one was built and where it went, how many claims are single-sourced and where, the open
decisions and where they went, and what the check and the prose checker
said. Then ask them to read the note. It counts as checked only after they
have.
