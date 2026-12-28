# Contributing

Bug reports, ideas and code are welcome. For anything larger than a small fix, open an issue first so we can agree on the direction.

## Work on the code

1. Fork the repository and create a branch from `main`, named like `fix/short-description`.
2. `python3 -m venv venv && venv/bin/pip install -r requirements-test.txt`
3. `venv/bin/python -m unittest discover -s tests`. No graphics card or model is needed.
4. If you change a text cleanup rule, add a test with a made-up sentence.
5. Open a pull request into `main`.

Never add book files, audio, or excerpts from books that are in copyright. By contributing you agree that your contribution is licensed under AGPL-3.0, like the rest of the project.
