---
engine: unreal
globs: **/Tests/**/*.cpp, **/*.spec.cpp, **/*Test.cpp
---

# Tests

- Load `code-tests-unreal`. The lightest type that proves the rule.
- Watch a new test fail before the fix. Do not loosen a test to make it pass.
- Slow tests, the ones that open the game or a screen, do not run at every change: `testruns.py due` says what is worth running now.
