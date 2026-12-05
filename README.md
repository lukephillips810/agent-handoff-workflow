# Agent Handoff Workflow

A reusable skill for coordinating bounded implementation lanes in a shared repository. It makes path ownership, dependencies, acceptance evidence and stopping conditions explicit before concurrent work begins.

```text
scope → ownership → contracts → bounded lanes → evidence review → integration
```

## What is included

- [SKILL.md](SKILL.md): the coordination workflow and decision boundaries.
- [templates/handoff.md](templates/handoff.md): a compact handoff format.
- [examples/board.json](examples/board.json): a synthetic three-lane plan.
- [check_board.py](check_board.py): checks ownership overlap, dependency cycles and acceptance evidence references.
- [test_board.py](test_board.py): executable structural failure cases.

Python 3.10+, no dependencies:

```sh
python check_board.py examples/board.json
python -m unittest discover -v
```

The checker supports literal relative path prefixes, not glob expressions. It checks structure and whether evidence references are present; an agent must open the referenced artifacts and assess their contents. A passing board does not prove the work passed review.

## Why this framework exists

Parallel work fails when several workers edit the same shared file, a dependency changes without notification, or a completion report substitutes for evidence. This workflow puts one owner on each path, treats shared interfaces as explicit contracts and requires integration checks before acceptance.

It does not start agents, grant permissions, enforce filesystem access or run an indefinite background loop. Use your host's existing agent tools only within the user's authorization. A single agent can use the same handoff format sequentially.

## Origin

Re-authored from multi-lane product development practices. Templates and examples are synthetic; no project inboxes, transcripts, operational boards or private strategy are included.

## Use as an agent skill

Clone this repository into a directory named after the repository, then place that directory in your agent's supported skills location. The root `SKILL.md` contains the entrypoint; keep its supporting files together. Alternatively, point an agent directly at `SKILL.md` for a single task. No global hooks or settings are installed automatically.

## License

MIT. See [LICENSE](LICENSE). All examples use synthetic data.
