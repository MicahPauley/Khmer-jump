# Language Jump — handoff notes

Live: https://micahpauley.github.io/Khmer-jump/language-jump/

What it is: a language-agnostic copy of Khmer Jump (Impossible-Game-style word runner). Known language on the left, learning language on the spikes.

How it is built: `tools/make_language_jump.py` reads `../index.html` (Khmer Jump), strips Khmer-only parts (Firebase multiplayer, Bible verses, IPA, recorded audio, dictionary data), adds language-pair profiles and overrides, and writes `language-jump/index.html`. Re-run it after changing Khmer Jump to pick up shared game changes (gameplay, levels, accolades, inventory, gem words, match report).

Key design:
- Profiles: `lj:profiles` / `lj:active` in localStorage; all other keys are namespaced `lj:<profileId>:`. Switching a pair reloads the page.
- Gems: rank 1-40 from word complexity by script (see `comboGroup` in the override block). No dictionary needed.
- Abilities (extra life, big jump, hint) work in solo play. Multi-choice became Hint.
- Accolade tabs: Words, Levels (first clear of each saved level), Reviews, Flawless (new words learned on a first attempt), Gems.
- Starter words for English -> es/fr/de/it/pt only (`LJ.starter`).

Not done yet: real compound-word analysis per language, UI translations, per-language voices beyond the browser's speech synthesis.
