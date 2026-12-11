# Changelog

## 0.3.0

- The explainer page is filed in the vault only and is never published as an
  artifact: a claude.ai artifact of a topic is the map skill's.
- The `map` skill: a chat on claude.ai reads one note through the vault
  connector and builds a click-through artifact from it, an overview of the
  parts of the topic and how they connect, with a detail for every part. It
  explains in its own words, adds background, never contradicts the note,
  loads nothing from outside, and checks coverage and links before it hands
  the map over.
- `examples/map/`: a map built from the sample DNS note, in the Catppuccin
  Mocha palette.

## 0.2.0

- An explainer page on request: one self-contained HTML file built only from
  the finished note, figure first, in the area's design profile, checked at
  390 px and 1280 px in headless Chrome, published as an artifact where the
  surface has them and filed in the folder `saga.explainers`.
- `examples/explainer/`: a sample note on DNS resolution, its explainer in
  the Catppuccin palette. `skills/saga/scripts/render.py` measures and
  screenshots a page at both widths.

## 0.1.0

- The `saga` skill: researches one topic, asks only what the topic leaves
  open, checks every claim against at least two independent sources and
  names them in the sentence, and writes or upgrades the note in its area's
  shape and language, with a diagram from the `diagram` skill by default.
- Hands a decision question to the vault's decision role instead of
  answering it, builds a deck only on request through the skill the config
  names, and checks every image and its own text for names, mail addresses
  and host names before anything is filed.
- The vault's areas, templates, design profiles and folders come from
  `AI/vault-roles.json` in the vault by default, under the key `saga`;
  `config.example.json` shows the shape.
