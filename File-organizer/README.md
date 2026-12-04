# Day 001 — File Organizer

A Python CLI that organizes files into folders based on their extensions. It previews changes by default, handles filename collisions, and ignores hidden files, symbolic links and subdirectories.

## Requirements

Python 3.10+; no third-party dependencies.

## Usage

```sh
python organizer.py ./demo
#Simulation (Dry Run) | The program analyzes the files in the demo folder and reports what it would do, but it does not perform any changes.

python organizer.py ./demo --apply
#Execution real | The --apply argument authorizes the program to actually create the folders and move the files.

python -m unittest discover -s tests -v
#Automation tests | Here, we are not directly running the organizer within the demo folder. Instead, we are automatically verifying that our code's features behave as expected, within controlled scenarios.

```

Create a demo directory and add disposable sample files before running. The `--apply` flag copies files to their category folders and removes the originals after successful copying. Existing destination files are not overwritten.

## Limitations

Only the top-level directory is processed. Classification is extension-based, not AI-based. File metadata is not preserved. Interrupted copies may leave partial destination files; there is no rollback or concurrent-execution guarantee. Use a disposable folder first.

## Learning goals

Pathlib, dictionaries, CLI arguments, safe defaults, collision handling and unit testing.
