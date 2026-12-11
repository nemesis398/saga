---
name: map
description: >-
  Build a click-through map of one note as an artifact on claude.ai: an
  overview that shows the parts of a topic and how they connect, and a detail
  for every part that leads on to the parts it links to. Use this when the
  user says map this note, make a topic map of a note, or explain a topic as
  a map, and names a note in the vault. The map is for learning the topic, not
  for presenting it. Prefer this over copying a deck or a page into an
  artifact, because a copy teaches nothing new.
---

# map

A topic map is an artifact that you build yourself, inside the chat, from one
note of the user's vault. The reader opens it, sees the parts of the topic
and how they connect, clicks a part to read about it, and follows its links
to the next part. It is made for one person to learn a topic, so it explains.

You do not research anything new and you do not touch the note. The note is
your base. This skill is the sibling of `saga`: `saga` writes and checks the
note, `map` turns the finished note into something to click through.

## What a map is not

- Not a page of text with boxes around it. Before any click, the overview
  shows how the parts connect.
- Not a deck and not a slide viewer.
- Not a copy of an HTML file or a page that was built somewhere else and
  pasted into an artifact. Build the map in this chat, as its own artifact.
- Not a second home for the note's knowledge. When the note changes, the map
  is built again from it, and nobody edits the map by hand.

## The input

The user names one note by its path relative to the vault root, for example
`Topics/How DNS resolution works.md`. When they name it by title only, find
it with the connector's `search_notes`, say which note you found, and go on
when the match is clear. When it is not, ask which one.

Read the note with the connector's `read_note`. When the note embeds a
diagram (an Excalidraw drawing or an image), try `read_image` on it: it shows
how the note itself draws the connections, and you can use that as a
reference for your links. When the connector does not return it, go on
without it and say so in the hand-over.

Notes that this note links to appear in the map as named leaves, with no
content of their own. Do not read them to copy their text into the map.

The map speaks the note's language. A German note gives a German map,
including the words on the buttons.

## The nodes

A node is a part of the topic. Take the parts from the note, in this order of
preference:

- In a note in `saga`'s topic shape (TLDR, how it fits together, what to do,
  for presentations, sources), the TLDR is the center. The steps and parts
  from "how it fits together" and "what to do" are the nodes.
- The section "for presentations" and the sources section are not nodes. A
  node's detail lists the sources the note gives for that part. Sources the
  note gives for the topic as a whole go with the center.
- In a note of another shape, a node is a heading, a bold-lead paragraph, or
  a list item that names a step or a part. The note's title and its opening
  paragraph make the center.

Keep a map to about 5 to 12 nodes besides the center. A note with more parts
gets its parts grouped under one node each, and the detail of that node lists
them. When a list item is only a small fact about a part, it belongs in that
part's detail, not in a node of its own.

You may add a node for background the note lacks, when the topic cannot be
followed without it. It is a node like the others.

## The links

Draw every link between nodes that you see, not only the ones the note spells
out: A feeds B, A comes before B, A configures B, A is a kind of B. Give each
link a short label in the note's language when the overview has room for it,
and a number when the order matters. Every node has at least one link, and
the overview must hold them all, so the reader sees how the parts connect
before the first click.

## Explaining

The map explains; it does not quote. Explain each part in your own words,
and add background knowledge where it helps someone learn the topic: why a
step exists, what happens when it fails, an example. Draw on what you know
and on the diagram. Run no search and no source check of your own for this.

One rule holds the freedom in place: nothing in the map may contradict the
note. When the note and what you know differ, the note wins in the map, and
you say in the hand-over where they differ. Do not mark in the map which
sentence comes from the note and which does not.

Write plainly, in short sentences. Keep the note's terms and its numbers as
they are. The map is private to the user, but the note syncs and may be shown
to others, so these rules hold for the whole map, for the text you add as much
as for the text you take from the note. The map holds none of:

- names of customers and colleagues;
- names of a third party's internal systems;
- mail addresses;
- host names, domains, IP addresses and URLs of internal systems;
- usernames, keys, tokens or anything else that looks like a credential.

Public vendors and products, and the authors and publishers of the sources the
note cites, are named as usual. Say "a customer's system" instead of a name.
Reserved example names such as `example.org` and documentation addresses are
fine. If the note itself holds a name from the list, leave it out of the map
and say so in the hand-over.

## The overview

The first thing the reader sees:

- The note's title, and the TLDR as one or two sentences under it.
- The map: the center and all the nodes, joined by the links, drawn as an SVG
  inside the artifact. Choose the layout from the note's shape: parts in an
  order (steps) go in a flow, from top to bottom on a phone; parts around one
  idea go around the center; parts in levels go in layers. Whatever you choose,
  the links show.
- Every node is a button: a named shape in the map that takes focus with the
  Tab key and opens with a tap, a click, Enter or Space. The nodes are in
  the order of the topic when the reader tabs through.
- The text on the map stays at 12 px or more at 360 px width. Draw the SVG
  with a `viewBox` about 360 units wide, set every label to 12 units or more,
  and let the SVG run the full width of the screen on the phone: give its
  figure a negative side margin that cancels the page's side padding, so the
  SVG is as wide as the viewport and 12 units render as 12 px at 360 px (and
  as 13 px at 390 px). With the padding left on, the SVG is narrower than the
  screen and the labels shrink below 12 px. Keep each label to a few words;
  the detail holds the rest.

## The detail

Clicking a node opens its detail, in place of the map or next to it, whichever
the width allows. The detail holds:

- the node's name as a heading, and the explanation of the part in a few short
  paragraphs;
- its steps as a list, when the note gives steps for it;
- the sources the note gives for it, when it has any;
- the nodes it is linked to, each as a button that opens that node, with the
  link's label ("next", "feeds", "configured by") in front of it;
- a way back to the overview, as a button, which also answers to the Escape
  key.

When the detail opens, move the focus to its heading, so a keyboard user and
a screen reader land in it. When the reader goes back, move the focus to the
node they came from.

A leaf for a linked note shows its name and says that the note holds more; it
has no detail.

## The artifact

- One artifact, HTML with its script inline, or React when the artifact type
  asks for it. The note's text and your explanations are embedded in it as
  data, and the script draws the detail from that data. Note text goes into
  the map as text, never as markup: set it with `textContent` or let React
  escape it, and never write it in with `innerHTML`.
- **The page loads nothing from outside.** A claude.ai artifact cannot, and
  the map does not try: no external script, font, stylesheet, image or
  request. The `saga` explainer page has a rule of no script; that rule
  belongs to the page in the vault and does not apply here, because the map
  needs script to open its details.
- Add a `viewport` meta tag. One column, text at 16 px or more, no sideways
  scrolling at 390 px width. Buttons at least 44 px high where they are
  HTML buttons.
- Colors and fonts come from the design system the user picked for the
  chat. When none is picked, use the look Claude gives an artifact by default
  and name no palette of your own. Either way keep enough contrast: text
  and links stay readable on their background.
- Everything works by touch and by keyboard, and it shows which node has the
  focus.
- The artifact stays private to the user's account. Do not share it unless
  the user asks.

## The check

Before you hand the map over, check it and say what you checked:

1. **Coverage.** List the note's headings, steps and list items. For each,
   name the node whose detail holds it, or the node that is it. Everything
   that is in the note is in the map, in a node or in one node's detail, with
   two exceptions: the section "for presentations", which is not part of the
   map, and any name from the list in "Explaining", which you left out and
   named in the hand-over.
2. **Contradiction.** Read every explanation you wrote against the note.
   Nothing in the map says the opposite of the note, changes one of its
   numbers or drops a caveat it makes.
3. **Links.** Every node is on the overview, every link on the overview is
   also in the details of both its nodes, and every button in a detail opens
   a node that exists.
4. **Names.** The map's text, its labels and its link texts hold none of the
   names in the list in "Explaining".
5. **Width.** You cannot measure the map at 390 px from inside a chat. Write
   "390 px not measured" in the hand-over, and ask the user to open the map
   on the phone. Never write "checked" for the width.
6. **Behavior.** You cannot click or press a key in the map from inside a
   chat. Say that opening a node, the links in a detail, the way back, the
   Escape key and the focus moves are "not tried", and ask the user to try
   them. Never write "tested" for them.

When a check fails, fix the map and run the check again. Say what you fixed.

## Handing it over

Give the artifact link and tell the user, in a few lines: the note you built
it from, how many nodes and links it has, what the check found, what you
could not do (the diagram if the connector did not return it, the width), and
where the map and the note differ. Say too that the map explains in your own
words and adds background, so it is not source-checked the way the note is.

Do not edit the note. When the user sees something wrong, they fix the note
first (with `saga`), and the map follows.

## When the note changes

A change to the note means a new version of the artifact in the same chat,
when that chat is still open: read the note again and rebuild the whole map
from it, then run the check again. Otherwise build a new map, and tell the user
that the old one is out of date.

The folder `examples/map/` in this repository holds a map built from the
sample note in `examples/explainer/`.
