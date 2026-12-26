"""Group independent tasks into parallel build stages from a JSON map of task names to prerequisites. Reject cycles and unknown tasks."""
import argparse
import json
import sys


def transform(text):
    from graphlib import TopologicalSorter
    graph = json.loads(text)
    if not isinstance(graph, dict) or any(not isinstance(v, list) for v in graph.values()):
        raise ValueError("Expected arrays of dependencies")
    for deps in graph.values():
        for dep in deps:
            if dep not in graph:
                raise ValueError(f"Unknown task {dep}")
    plan = TopologicalSorter(graph)
    plan.prepare()
    waves = []
    while plan.is_active():
        wave = sorted(plan.get_ready())
        waves.append(wave)
        plan.done(*wave)
    return waves


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r", encoding="utf-8"),
                        default=sys.stdin, help="UTF-8 file (default: stdin)")
    args = parser.parse_args()
    try:
        result = transform(args.file.read())
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
