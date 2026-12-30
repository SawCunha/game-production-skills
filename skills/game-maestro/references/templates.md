# Templates and folders

## Contents
- Folder tree
- Index
- Versions
- STATUS.md
- game.md (fast track)
- Frontmatter and states

## Folder tree

```
docs/
├── INDEX.md                  generated: what each file holds, its size and sections. Read first
├── STATUS.md                 phase, track, current version, locked decisions
├── improvements.md           ideas and requests not chosen yet
├── design/                   what the game is today
│   ├── game.md               fast track: everything on one page
│   ├── concept.md, loop.md, scope.md, ...   full track
│   ├── naming.md             title, names and descriptions
│   ├── story/                story.md, bible.md, narrative.md, lines.csv, validation.md, scenes/, storyboards/
│   ├── levels/
│   └── playtests/
├── technical/                how it is made today
│   ├── architecture.md       full track
│   ├── decisions/
│   └── survey.md             project that already existed
├── versions/                 the work, one folder per version
│   ├── v1.0.0/               closed: read only if needed
│   │   ├── summary.md        one line per thing done
│   │   └── tasks/, fixes/, ...
│   └── v1.1.0/               current: the only one read
│       ├── milestones/       E01-name.md (full track)
│       ├── tasks/            T001-name.md
│       ├── fixes/            C001-name.md
│       ├── changes/          M001-name.md
│       ├── test-plan.md      what is tested, by whom, when and where
│       ├── rounds/           R01-name.md, live test rounds
│       ├── plans/            T001.md, the subagents' plan
│       └── release.md
└── closing.md
CHANGELOG.md                  what changed, for players
```

Folder names, file names, frontmatter keys and states are always in English. The text follows `core.document_output_language`.

## Index

`docs/INDEX.md` exists so that nobody reads the whole folder. One line per file: size in tokens, what it is about and the line where each section starts. `project.py status` rewrites it by itself, and so does `docs.py index`. Do not edit it.

1. Read `INDEX.md`, and nothing else in `docs/` before it.
2. Open only what the task needs. In a file over 1,000 tokens, only the section: `docs.py read design/story/bible.md "King Brás"`, or the lines the index gives.
3. Do not know where it is? `docs.py find "burned fingers"` returns file, section and line.
4. When calling a subagent, pass the files **and sections**, not "read docs".
5. To make the index say more, write a `summary:` line at the top of the file. Otherwise it uses the title and the first sentence.

A subject that grew past 200 lines becomes a folder with one file per part, as `story/scenes/` is: whoever works on one scene does not pay for the other eight. `docs.py tidy` moves story files left loose in `design/` by versions before 1.5.0.

## Versions

Work is separated by version to spend fewer tokens: `working_version` in `STATUS.md` says which folder is current, and every script reads only that one.

- **Do not open or search an earlier version by default.** Exclude `docs/versions/` from wide searches, except the current folder. `design/` and `technical/` already describe the game as it is.
- **When you need the past** (why something was done, a defect in an old part), search first, then open only the file it points to:

  ```bash
  uv run scripts/project.py search "drone route" --root .
  ```

  The next step, if that is not enough, is the `summary.md` of the likely version.
- **Changing version:** `project.py version v1.1.0` closes the current one, writes its `summary.md` and moves what is still open. Ids never restart.

The script warns when a file read all the time passes 200 lines, and says what to move.

## STATUS.md

`project.py init` creates it. The frontmatter is fixed:

```markdown
---
track: fast
phase: idea
engine: Unity 6000.7
working_version: v0.1.0
published_version: none
---
```

Sections: locked decisions still in force (date, decision, reason), open questions, phase log (date, phase or track change, evidence). The log goes to the summary when the version closes.

## game.md (fast track)

```markdown
# [Working title]
**In one sentence:**
**The player:** is ___ who needs ___, but ___.
**Should feel:**
**Pillars:** 1. ___ (so we will not have ___) 2. ___ 3. ___

## Loop
The player ___ to ___, which allows ___.
Mechanics: [name, rule with numbers, how it fails]

## Killer question
If ___ is false, the game does not work. I test it with ___.
Test answer (date):

## Fits the time
I have ___ h until ___. In: ___. Out: ___. If late, I cut first: ___.

## Technical
Engine, platform, languages of the game's text, packages, where the numbers live, code rules.

## Done when
[3 to 5 sentences checked by playing]
```

## Frontmatter and states

Every file in a version folder starts with frontmatter that the script reads.

| Type | Fields | States |
|---|---|---|
| Milestone (`milestone`) | id, status | `backlog`, `doing`, `done`, `cancelled` |
| Task (`task`) | id, status, milestone, skills | `backlog`, `ready`, `doing`, `review`, `done`, `cancelled` |
| Fix (`fix`) | id, status, severity, skills | same as task |
| Change (`change`) | id, status | `proposed`, `accepted`, `refused` |
| Test round | id, status, kind, build, after, result | `doing`, `done`, `cancelled`. Only `rounds.py` creates and closes it |

- `backlog`: only the idea. `ready`: file complete, ready to start. `doing`: in progress. `review`: built, still to be checked in the game. `done`: done with evidence.
- Severity (`severity`): `blocker` (cannot play, or loses progress), `high`, `medium`, `low`.

Create files with the script, which numbers them:

```bash
uv run scripts/project.py new task "Tower shoots the nearest" --root . --milestone E01
uv run scripts/project.py new fix "Drone goes through the wall" --root . --severity high
uv run scripts/project.py new change "Swap fixed routes for a maze" --root .
uv run scripts/project.py new milestone "One playable route" --root .
```
