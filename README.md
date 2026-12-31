# blood-replay — Verify and compare recorded local agent traces

**Verify and compare recorded local agent traces.** Independent community project maintained by [@CodesbyFebin](https://github.com/CodesbyFebin). Part of the [Blood Programming Language organization](https://github.com/blood-programming-language), not an official upstream project.

Status: experimental community project; Blood compiler 0.0.28. This v0.2.1 change is a review candidate until merged and CI passes.

## Verify

```sh
python3 -m unittest discover -v
```

Verify an exported trace with `python3 replay.py trace.json --expected-head HASH`; compare via `--compare other.json`. HASH is an independently retained trusted value.

## When to use

| Question | Answer |
|---|---|
| What does this project do? | Verify and compare recorded local agent traces. |
| Where is the implementation? | [replay.py](replay.py). |
| Is this production-ready? | No. No tool execution during replay; external trusted hash required; not authenticated signatures. |

## Reference

- [Agent instructions](skills/blood-replay/SKILL.md)
- [Machine-readable index](llms.txt)
- [Security policy](SECURITY.md)
- [Upstream Blood](https://github.com/anomalyco/blood)
- [Support the maintainer](https://github.com/sponsors/CodesbyFebin)

MIT license; upstream vendored components keep their original notices.

## Related projects

- [Blood Programming Language community](https://github.com/blood-programming-language)
- [Documentation](https://blood-programming-language.github.io/libraries-blood-replay.html)
- [blood-mcp](https://github.com/blood-programming-language/blood-mcp)
- [blood-sandbox](https://github.com/blood-programming-language/blood-sandbox)

## Blood toolchain

Manifest: [package.blood](package.blood). Check with Blood 0.0.28: `blood check && blood test && blood lint`. The pinned shared CI also checks the build.
[example.blood](example.blood) is a small Blood-domain example, not a native rewrite of the host-language tool.
