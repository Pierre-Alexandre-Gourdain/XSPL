# XSPL — project guide for contributors and AI assistants

This file is the durable project context. Read it together with [EDITORIAL_GUIDE.md](EDITORIAL_GUIDE.md), [RESEARCH_FRAMEWORK.md](RESEARCH_FRAMEWORK.md), [EDUCATION_FRAMEWORK.md](EDUCATION_FRAMEWORK.md), [PROJECT_LOG.md](PROJECT_LOG.md) and [README.md](README.md) before changing the site. The repository, not a previous conversation or its memory, is the source of truth.

## Identity and purpose

- **Name:** XSPL — eXtreme State Physics Laboratory.
- **Affiliation:** Department of Physics and Astronomy, University of Rochester.
- **Maintainer:** Pierre-Alexandre Gourdain.
- **Repository:** https://github.com/Pierre-Alexandre-Gourdain/XSPL
- **Public website:** https://pierre-alexandre-gourdain.github.io/XSPL/
- Goal: a visually appealing scientific magazine and searchable academic research repository that explains papers, connects experiments, theory and computation, and supports teaching and software dissemination.
- Keep the owner’s maintenance burden low: editing should be possible through GitHub and assistance, without a local Quarto installation or separate CMS/database.

## Start of a new session

1. Confirm access to the repository and inspect the current `main` HEAD and relevant files. Read this guide, the log, README, `_quarto.yml`, and the workflow before architecture changes.
2. Check the latest GitHub Actions run. Do not assume an older successful deployment is the latest revision or that the live site matches an unbuilt commit.
3. Identify the user's requested change, relevant scientific sources and any approval needed. Keep scope focused.
4. Work from the actual latest source; do not overwrite user changes, recreate the project, rely on remembered paths without checking, or replace Quarto with a different stack without agreement.

## Architecture

| Path | Purpose |
| --- | --- |
| `_quarto.yml` | Website config, Quarto render scope, navigation, shared formatting and MathJax |
| `index.qmd` | Magazine-style landing page; selected research listing automatically pulls the latest three articles by date |
| `research.qmd`, `research-*.qmd` | Approved research-area index and five introductory research overview pages |
| `publications.qmd` | Searchable/filterable article grid |
| `people.qmd`, `teaching.qmd`, `outreach.qmd`, `software.qmd` | Supporting sections |
| `styles.css` | Shared custom visual identity |
| `assets/`, `papers/<slug>/cover.jpg` | Site and article imagery |
| `papers/<slug>/index.qmd` | Individual science summary |
| `templates/paper.qmd` | Reusable starter (not rendered) |
| `tools/generate_illustrations.py` | Generator for starter analytical illustrations |
| `.github/workflows/pages.yml` | GitHub Actions: Quarto build, upload and Pages deployment |
| `PROJECT_LOG.md` | Append-only decisions, work history and handover |

Quarto renders to `_site/` (ignored by Git). The GitHub workflow runs on pushes to `main` or manual dispatch; GitHub Pages uses GitHub Actions as its source. Preserve this simple static architecture. Do not commit generated HTML, caches, virtual environments or unpublished files. A user can optionally preview locally with `quarto preview` or compile with `quarto render`.

## Design conventions

Follow [EDITORIAL_GUIDE.md](EDITORIAL_GUIDE.md) for the approved scientific writing, scientific figures, article structure, accessibility and editorial style standards.

- Preserve the site-wide footer credit “Science-fed · AI-generated website”. It describes AI assistance in the website's production, not the provenance of the underlying science; continue to identify original research, sources, and scientific evidence responsibly.
- Maintain the approved original navy (#102337), warm ivory (#f8f6f0), and copper (#b86f3c) editorial appearance unless the user requests a redesign.
- Use elegant serif headlines, readable sans-serif text, generous whitespace, responsive layouts, strong contrast and descriptive alternative text.
- Prioritize visually meaningful scientific images over decorative fillers. Use figures with provenance, captions and readable labels. Existing cover and hero images are analytical illustrations, not experimental or simulation results; do not imply otherwise.
- Keep navigation and article metadata consistent. Avoid hard-coding paper cards on the homepage; use Quarto listings so adding an article updates the site.
- A paper summary should work for an informed non-specialist while remaining rigorous enough for a physicist. Equations can use LaTeX via MathJax, and references can use BibTeX where appropriate.

## Adding or updating a scientific article

1. Use an authorized scientific paper (PDF, LaTeX, or a public primary source). Identify what is published, accepted, preprint or unpublished.
2. Verify citation details, authorship, dates, DOI, scientific findings, definitions, units and limitations. Cite the original paper; do not invent results, claim that preliminary work is established, or overstate findings.
3. Copy the relevant structure from `templates/paper.qmd` into `papers/<descriptive-slug>/index.qmd`. Include YAML fields `title`, `description`, `date`, `categories` and `image`. Prefer the paper's verified publication date; separate the original publication date from any update date.
4. Write a clear accessible title and concise synopsis, then the scientific question, approach, results, implications and source links. Add equations and figures only when they aid understanding; explain symbols and provide the needed context. Preserve the original bibliographic title and DOI even if the summary headline is shorter.
5. Add a genuine approved figure or clearly labeled original illustration as the cover. Provide image provenance and do not post copyrighted publisher figures, manuscripts or sensitive data without permission. Prefer the owner's approved figures and links to published copies.
6. Show the draft with the scientific claims and figures to the owner for review before publishing a new paper summary. If only an abstract was consulted, say so; do not pretend the full paper was read.
7. After approval, commit the article and assets together. Check that listings, links, images, math and navigation render. A push to main may immediately publish the content.

## Changes, privacy and verification

- Respect the owner's instructions and use only the repository named above. Do not change repository visibility, permissions, GitHub Pages settings, deployment destination, domain or public identity without explicit authorization.
- Keep credentials, internal research, unpublished manuscripts, private correspondence and personal information outside public commits and website assets. Remember that a public site can be readable even when source is private; drafts in a public Git repository are public even if excluded from rendering.
- Use a branch/PR for larger or uncertain revisions; commit a clearly requested and reviewed small change to main if appropriate. Preserve existing content. Use descriptive commit messages and never force-push across unexpected changes.
- Verify every edit against current source. After publishing, inspect the Actions build and deploy separately; run the workflow manually via GitHub if necessary. Inspect the actual rendered pages where possible, including mobile layout, listings, images and math. State any unverified parts, rather than asserting success.
- Append a concise entry to PROJECT_LOG.md for each substantive work session: date, what changed, decisions, source or commit references, build/deployment status, known issues and next actions. Do not duplicate the full conversation. Update these rules only when the owner changes a durable convention.
- Do not store private chat transcripts, access tokens, or speculative personal details in the repository.

## Current priorities

See [PROJECT_LOG.md](PROJECT_LOG.md) for the current checkpoint and next tasks. In particular, the initial article text and analytical images are starting material awaiting scientific and figure-level review, not a final laboratory publication catalog.
