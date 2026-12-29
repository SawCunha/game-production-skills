---
name: unreal-editor-data
description: Stores the game's numbers in Unreal Editor 5 in Data Tables, Curve Tables and Data Assets, with CSV import and Blueprint use, to balance without recompiling. Use when the user mentions a Data Table, Curve Table, Data Asset, importing CSV or a spreadsheet into Unreal, a table row, balancing through the editor or numbers scattered in Blueprints. Not for deciding the numbers (gd-balancing, gd-economy) or loading assets through C++ (partner ue-data-assets-tables).
---

# Game data in Unreal

**Single goal:** take the numbers out of the logic and put them in tables the designer changes alone.

**Team:** one `game-programmer` (Sonnet) builds, only one at a time in the editor. C++ code the level uses can go to another, at the same time. Rules in `../game-maestro/references/team.md`. If you are already a subagent, do the work directly.

## Research before changing anything

1. **Version** in the `.uproject` and what the project already uses. Do not create a second source for the same number.
2. **How it works and is applied:** `references/research.md`.
3. **What is expected:** read the CSVs from `gd-balancing`. Who will edit, in the editor or a spreadsheet?

## Choose the format

| Need | Use |
|---|---|
| Many rows with the same columns (towers, items) | **Data Table** |
| A number that changes with level or time (health per wave) | **Curve Table** |
| An item with many references and variations | **Data Asset** |
| A single number of one Blueprint | An editable variable on the instance |

## Steps

1. **Define the source of truth:** the CSV or the editor. Never both. With CSV, nobody edits the table in Unreal, because the next import erases it.
2. **Create the row structure.** In Blueprint, *Blueprint > Structure*. In C++, ask the partner skill for a struct inheriting from `FTableRowBase`. Put the unit in the name: `RangeCm`, `CooldownS`.
3. **Prepare the CSV:** the first column is **Name**, the key. The others match the struct's names. A short key, without spaces, that never changes (`Tower_Ice`).
4. **Import:** Content Browser, *Import*, choose DataTable and the row type. Leave **Ignore Extra Fields** and **Ignore Missing Fields** off, so errors show.
5. **Use it in Blueprint:** a variable of type **Data Table Row Handle**, with table and row chosen in Details, and the **Get Data Table Row** node. Always handle the row-not-found output.
6. **Curves:** import as CurveTable and choose the interpolation: Constant for steps, Linear or Cubic for a continuous rise.
7. **Update:** right-click the asset, **Reimport**. It reads the same file path, so keep the CSV in a fixed place in the project.
8. **Read at the moment of use.** Copying the value at game start hides later changes.

## Check

- A number changed in the CSV, was reimported, and the game changed without recompiling.
- A wrong row name gives a clear warning, not a silent zero.
- Searching Blueprints for the old number finds no lost copy.
- Every row was used in a quick test, for example by creating one of each.
- The CSV is under version control.

## Pitfalls

- **Decimal separator.** Spreadsheets in some languages, including Portuguese, export `1,5` and use `;`. Unreal expects `1.5` and commas between columns. Check the file in a text editor.
- **Renaming a struct column** can reset values. Export first.
- **Direct references to heavy meshes** in the table load everything together. Use soft references.
- **Changing a row's key** breaks whatever pointed to it.

## Code skills to combine

`ue-data-assets-tables`, `unreal-blueprints`, `ue-gameplay-abilities`.
