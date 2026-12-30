# Story divided by episode

For a story with more than 10 scenes, or told in parts. A short one stays in a single `story.md`.

```
docs/design/story/
├── story.md          the campaign: sentence, synopsis, main characters, promises that cross episodes, episode table
├── bible.md          sheets, places, rules and facts used in more than one episode
└── episodes/
    └── MG/
        ├── episode.md     what changes, its scenes and promises, and who and what exists only here
        ├── scenes/        MG-S1.md, MG-S2.md...
        ├── storyboards/   MG-S6.md
        ├── lines.csv
        └── INDEX.md       generated
```

```bash
uv run scripts/story.py episode MG --title "Minas Gerais" --root .   # creates it, and moves into it the scenes that were loose in story/
uv run scripts/story.py check --root .                               # joins everything, in the order of the table
uv run scripts/book.py check --episode MG --root .                   # shows only what is about this one
uv run scripts/book.py build --episode MG --root .                   # its own page
```

## Rules

- **Id:** capital letters, short, starting with a letter: `MG`, `E1`. Scene `MG-S1`, promise `MG-P1`. Two equal ids are an error. A line's id has no hyphen: `MG_S1_NILCE_010`. Ids of lines already written do not change.
- **The order is the one in the table** of `story.md`, whose first column is `Episode`:

  ```markdown
  | Episode | Title | What changes in the story | Status |
  |---|---|---|---|
  | MG | Minas Gerais | Nilce finds out the salt road was torn down | done |
  | ES | Espírito Santo | | idea |
  ```

- **Where a thing lives:** used in one episode, in that `episode.md` (tables `Character`, `Place` and `Fact` work there too). Used in two, in `story.md` or `bible.md`. Never in both.
- **Promises that cross episodes** go in `story.md`. `Planted` and `Paid` accept a whole episode while its scenes do not exist: `MG-S1, ES` and `DF`. The script already checks the order.
- **One episode at a time:** steps 5 to 10 for one, `Step: done` in its `episode.md`, and then the next. `project.py status` says which one is open and what it lacks. The first one done, playable and tested, teaches what the others need.
- **Reading:** `story.md`, `bible.md` by section, and one episode folder. Not the neighbors.

## A big file with one part per episode

A file with one section per state (gangs, resources) is split without rewriting anything:

```bash
uv run ../game-maestro/scripts/docs.py split design/story/gangs.md --level 3 --name "\b([A-Z]{2}):" --to "design/story/episodes/{name}/gang.md" --root .
```

`--level` is the heading level of each part, and `--name` takes the episode id from the heading. What does not match stays in the file. Commit first.
