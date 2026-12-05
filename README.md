# Him

Him is a tiny command-line task tracker written in Python. It stores tasks in a local JSON file and has no third-party dependencies, so it is easy to run, read, and extend.

This is an early-stage project. It is useful as a small personal task list and as a starter codebase for learning Python CLI design, JSON storage, and unit testing.

## Features

- Add tasks
- List tasks
- Mark tasks as done
- Remove tasks
- Store tasks locally in JSON
- Run tests with Python's built-in `unittest`

## Usage

```bash
python him.py add "Read chapter 4"
python him.py list
python him.py done 1
python him.py remove 1
```

By default, Him stores tasks in `~/.him_tasks.json`. Set `HIM_DATA_FILE` to use a different file:

```bash
HIM_DATA_FILE=./tasks.json python him.py list
```

## Development

Run the tests:

```bash
python -m unittest
```

## Roadmap

- Add due dates
- Add task priorities
- Add search and filtering
- Package Him for easier installation

## License

Apache License 2.0. See `LICENSE` for details.
