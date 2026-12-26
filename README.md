# build-wave-plan

Group independent tasks into parallel build stages from a JSON map of task names to prerequisites. Reject cycles and unknown tasks.

Requires Python 3.10+ and uses only the standard library. Reads one UTF-8 file or standard input into memory. No network requests or input file changes.

## Try it

```sh
python3 main.py example.txt
python3 main.py < example.txt
```

### Sample input

```text
{"test":["build"],"lint":[],"build":[]}
```

### JSON output

```json
[
  [
    "build",
    "lint"
  ],
  [
    "test"
  ]
]
```

Run the tests from this directory with `python3 -m unittest`. Use `python3 main.py --help` for CLI options.
