# Plan: <goal in the user's words>

**Size:** <tiny | small | medium | large> · **Project:** <new | existing> · **Playbook:** <name or none> · **Lenses:** <names>

## Goal
<One sentence. What the user can do when this is done that they cannot do now.>

## Decisions made for you
<!-- One line each: the choice, the default you took, why. The user can override any line. -->
- <Decision>: <default>, because <reason>.

## Files
<!-- Exact paths. Mark new files with (new). -->
- `<path>` (new): <what it holds>
- `<path>`: <what changes>

## Out of scope
- <What you are deliberately not doing, so nobody expects it.>

## Risks
- <The one or two things most likely to go wrong, and how the plan handles them.>

## Checks
<!-- 3 to 8. Each is a claim plus a command that exits 0 only when the claim is true.
     Format must stay exactly: "- [C1] claim" then an indented "run:" line. -->
- [C1] <claim a user would care about>
  run: <command>
- [C2] <claim>
  run: <command>
- [C3] The existing test suite still passes
  run: <the project's test command from the map>
