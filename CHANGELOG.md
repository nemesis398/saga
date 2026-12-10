# Changelog

## Unreleased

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
