---
engine: unreal
globs: **/Source/**/*.h, **/Source/**/*.cpp
---

# C++ of the game

- Load `code-quality-cpp` before writing or changing, unless it is already in this conversation. For the subject itself, find the skill with `route.py search`.
- Languages of names and comments come from `.skills-jogo/config.toml`. Text the player reads uses `FText`, never loose in the code.
- Work with a task or fix file? Its criteria and `skills:` rule. One feature at a time.
- A changed header or `UPROPERTY` needs a full build with the editor closed, not Live Coding.
