# Research: data in Unreal

Checked on 2026-12-28 in the UE 5.9 documentation.

## How it works
- **Data Table**: rows with the same structure. The Name column is the key. Accepts numbers, text and asset references.
- **Curve Table**: numbers only. After Name, each column is an X value and each cell is the Y. It can be a simple or rich curve, editable in the editor itself.
- **Row Handle**: stores table and row name, for the designer to choose in Details.

Data Table example:

    Name,Cost,Dps,RangeCm
    Tower_Basic,100,20,800
    Tower_Ice,150,8,700

Curve Table example (enemy health per wave):

    Name,1,5,10,20
    Drone,50,90,160,400
    Armored,200,340,600,1500

An asset reference inside the CSV needs double quotes around the type.

On import, the default key is Name in JSON and the first field in CSV.

In C++, a lookup result should not be stored beyond the function, so a reimport takes effect.

## How it is applied
1. The designer adjusts the spreadsheet and runs `cost_curve.py`.
2. Exports the CSV to a fixed source folder under `Content/`.
3. Reimport and test.

## What to expect
- A balancing round takes minutes.
- The CSV's history shows who changed what and when.

## Sources
- https://dev.epicgames.com/documentation/unreal-engine/data-driven-gameplay-elements-in-unreal-engine
