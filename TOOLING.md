# Meridian Outfitters — Workstation Tooling

## Operating Environment
- OS: Ubuntu 26.04 (WSL)
- Python environment: `.venv`
- Python version: 3.14.4

## Docker
- Docker Engine: 29.10.1
- Docker Compose: v5.8.1

## Analysis Toolchain

| Tool | Verified Version |
|---|---|
| Git | 2.53.0 |
| Python | 3.14.4 |
| pip | 25.1.1 |
| curl | 8.18.0 |
| dig | 9.20.24-1ubuntu0.5-Ubuntu |
| ExifTool | 13.50 |
| theHarvester | 5.0.0 |
| Graphviz | 14.1.2 |

## Python Libraries

Package versions recorded in `tooling-pip-freeze.txt`.

Required libraries:
- requests: 2.34.2
- beautifulsoup4: 4.15.0
- pandas: 3.1.2
- matplotlib: 3.11.2

## Docker Images

| Image | Status |
|---|---|
| meridian-target:latest | Present |
| mailhog/mailhog:latest | Present |
| gophish/gophish:0.12.1 | present |

## Verification Notes
- Tool versions were collected from the local Ubuntu terminal.
- Python virtual environment was created and activated.
- Python package inventory was saved in `tooling-pip-freeze.txt`.
- MailHog and GoPhish images have  been verified.
