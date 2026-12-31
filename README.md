# data-science-notes

Structured lecture notes and hands-on practice materials covering essential skills for data scientists.
Lessons are authored as interactive Jupyter Notebooks (`.ipynb`) paired with Obsidian-compatible Markdown documentation and index files.

Browse available topics starting from the root index: [index.md](index.md).

## Installation Guide

### Prerequisites

- [Git](https://git-scm.com/)
- [Conda](https://docs.conda.io/) (Miniconda or Anaconda, Miniforge is available)
- [VS Code](https://code.visualstudio.com/) with the Jupyter extension (or JupyterLab / Jupyter Notebook)
- *(Optional)* [Obsidian](https://obsidian.md/) for reading Markdown notes and index files

### 1. Clone the Repository

```bash
git clone https://github.com/DigitalFolks55/data-science-notes.git
cd data-science-notes
```

### 2. Create and Activate the Conda Environment

Create the `ds-notes` environment with Python 3.12:

```bash
conda create -n ds-notes python=3.12 -y
conda activate ds-notes
```

### 3. Install Dependencies

Install the required Python packages from [requirements.txt](requirements.txt):

```bash
pip install -r requirements.txt
```

### 4. Register the Jupyter Kernel

Register `ds-notes` so you can select it in VS Code or Jupyter:

```bash
python -m ipykernel install --user --name ds-notes --display-name "ds-notes"
```

Open any `.ipynb` notebook, click **Select Kernel**, and choose **`ds-notes`**.
For alternative `uv`-based kernel setup instructions, see [How to enable jupyter notebook kernel.md](python/How%20to%20enable%20jupyter%20notebook%20kernel.md).

## Versioning & Release Workflow

Releases follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html) starting from `v0.0.0` and are automated via GitHub Actions:

- **CI** ([ci.yaml](.github/workflows/ci.yaml)): Validates pull request titles against Conventional Commits and clears Jupyter notebook outputs.
- **CD** ([cd.yaml](.github/workflows/cd.yaml)): When a pull request is merged into `main`, bumps the version from the PR title, updates [CHANGELOG.md](CHANGELOG.md), pushes the Git tag (`vX.Y.Z`), and creates a GitHub Release.

### PR Title Convention

Format: `<type>(<optional scope>)[!]: <description>`

| Bump | PR Title Prefix | Description |
| --- | --- | --- |
| **Major** (`X.0.0`) | `<type>!:` or `<type>(<scope>)!:` | Breaking changes (restructuring folders/curriculum, breaking environment upgrades) |
| **Minor** (`0.Y.0`) | `feat:` or `feat(<scope>):` | New lecture notebooks, topic folders, exercises, or template features |
| **Patch** (`0.0.Z`) | `fix:`, `docs:`, `refactor:`, `perf:`, `build:`, `chore:`, `ci:`, `style:`, `test:`, `revert:` | Fixes, documentation updates, refactoring, dependencies, and maintenance |

