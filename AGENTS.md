# AGENTS.md

## Project

Repository name: `data-science-notes`

This repository develops structured lecture notes covering essential skills for data scientists.
Primary learning materials are Jupyter Notebooks (`.ipynb`) combining conceptual explanations with hands-on practice, supported by Obsidian-compatible Markdown documentation and index files.

## Working Language

- Write all explanations, documentation, headings, notebook prose, and code comments in English unless requested otherwise.
- Use English for file names, module names, class names, function names, and variable names.

## Notebook Development Principles

1. **Format**: Create lecture materials as Jupyter Notebooks (`.ipynb`) stored in the user-defined folder (for example, `python/fundamental/`, `python/intermediate/`, `python/advanced/`, or a new topic folder).
2. **Template Compliance**: Follow the canonical template at `utils/Jupyter notebook template.ipynb` so every new notebook shares consistent structure and styling:
   - **Hero banner**: Styled `<div class="hero">` containing the subtitle badge, `<h1>` title, a concise 2–3 line description, and a **Lecture goal**. If the lecture title or subtitle is not provided in advance, ask the user before generating.
   - **Learning Roadmap**: Summary table (`Part | Section | What you will learn`) followed by a `⚠️ <strong>Trainee prompt:</strong>` warm-up question.
   - **Section hierarchy**:
     - `# N. Title` for major parts
     - `## N) Sub title` for subsections
     - `### 🗓️ Session` for session topics
     - `---` horizontal rules between major sections
   - **Explanations & Examples**:
     - Use concise prose and Markdown tables where helpful.
     - Highlight cautions and common pitfalls with `⚠️ <strong>Important:</strong>`.
     - Include runnable code cells for every session/topic, ending with `# Press shift+enter to run the code`.
   - **Closing sections**:
     - `# N. Exercises` with `# Write your code here` starter cells, followed by `## Exercise Answers`.
     - `# N+1. Key Terms` with a `Term | Meaning` table.
     - `# N+2. Wrap-Up` with a recap table, core takeaways, and `⚠️ <strong>Exit ticket:</strong>`.
     - **Development log footer**: `© Training material was developed by dfolks.` with a `Date | Log` table.
3. **Content Scope**: Cover all user-defined topics first. You may include additional concepts, edge cases, or practical patterns when they meaningfully strengthen understanding—call out any additions clearly in your summary.
4. **Kernel & Clean Outputs**:
   - Target the `ds-notes` Conda kernel (`display_name: "ds-notes"`).
   - Verify that notebook code runs without errors in the `ds-notes` environment, then keep saved notebooks clean with cleared outputs (`outputs: []`, `execution_count: null`) so learners can run cells themselves.

## Documentation Policy

- Write all `.md` documentation files in **Obsidian-compatible Markdown** (standard Markdown headings, tables, callouts, and relative links).
- Use relative, URL-encoded links (for example, `[Python fundamental - Class.ipynb](Python%20fundamental%20-%20Class.ipynb)`) so links work cleanly in both Obsidian and GitHub.
- Keep the root index (`index.md`) up to date whenever top-level topic folders are added, renamed, or removed—linking each topic to its folder index (`<topic>/<topic>.md`, such as `[python/python.md](python/python.md)`).
- Keep folder index files (`<folder>/<folder>.md`, such as `python/python.md` and `python/fundamental/fundamental.md`) up to date whenever notebooks, notes, or subfolders are added, renamed, or removed—include both the link and a concise description.
- Update `README.md` whenever repository overview, setup instructions, or workflow documentation changes.
- Do not commit local Obsidian workspace settings (`.obsidian/` is ignored via `.gitignore`).

## Dependency Policy

Manage Python and package dependencies with **Conda** using the `ds-notes` environment.

### Standard Commands

```bash
conda activate ds-notes
conda install -n ds-notes <package>
conda install -n ds-notes -c conda-forge <package>
conda remove -n ds-notes <package>
conda run -n ds-notes <command>
conda list -n ds-notes
```

- Prefer Conda packages (default or `conda-forge` channel). Only use `conda run -n ds-notes pip install <package>` when a package is unavailable on Conda channels, and state why.
- Keep dependency manifests (such as `requirements.txt` or `environment.yml`, when maintained) synchronized after environment changes.

### Adding New Dependencies

Before installing a new package into `ds-notes`, explain:

- **Why it is needed** (and which notebook or topic requires it)
- **Alternative options** (for example, Python standard library or already-installed packages)
- **Environment impact** (Python version, binary dependencies, or channel/solver conflicts)
- **License or reproducibility concerns**, if relevant

## Task Workflow

For each lecture-note task:

1. Clarify missing inputs upfront (target folder, lecture title/subtitle, and topic list) if not already provided.
2. Author or update the notebook following `utils/Jupyter notebook template.ipynb`.
3. Verify code cells in the `ds-notes` environment and save the notebook with cleared outputs.
4. Update the root index (`index.md`), relevant folder index `.md` file(s), and `README.md` (if applicable).
5. Report what was created or updated, any extra topics added, and any follow-up recommendations.
