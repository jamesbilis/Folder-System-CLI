# Folder System CLI (JSON + Disk Export)

Interactive command‑line program to create a virtual folder tree, add files/folders, navigate, and export the structure to your disk.
The original program logic is in `folder_system.py` (ported from your submission).

## Features
- Add files and subfolders
- Navigate between folders
- Print tree structure
- Export folder structure to your filesystem
- Persistence via `folder_data.json`

## Run locally (no Docker)
```bash
python3 folder_system.py
```

## Docker
Build the image:
```bash
docker build -t folder-system-cli .
```

Run it (persisting your saved data and exports to a local `data/` folder):
```bash
mkdir -p data
docker run --rm -it -v "$PWD/data:/data" folder-system-cli
```

- The app runs interactively.
- Saves `folder_data.json` to `/data` inside the container (so it appears under `./data/` on your host).
- When you choose **Export Folder Structure to Disk**, it writes to `/data/<Start Folder>/...` (and thus to your local `./data/` path).

## Project structure
```text
folder-system-cli/
├─ Dockerfile
├─ .dockerignore
├─ README.md
└─ folder_system.py
```

## Notes
- Uses `python:3.12-slim` with no extra dependencies.
