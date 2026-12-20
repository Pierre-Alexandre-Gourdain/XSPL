# XSPL — eXtreme State Physics Laboratory

A Quarto website that can be maintained directly in the GitHub browser editor. The main branch stores source only; GitHub Actions renders and deploys the generated website.

## Project continuity

**[START HERE — new contributors and AI assistants](START_HERE.md).** Before changing the website, read [AGENTS.md](AGENTS.md) for project conventions, [EDITORIAL_GUIDE.md](EDITORIAL_GUIDE.md) for writing and design standards, [RESEARCH_FRAMEWORK.md](RESEARCH_FRAMEWORK.md) for the research taxonomy, [EDUCATION_FRAMEWORK.md](EDUCATION_FRAMEWORK.md) for teaching and outreach, and [PROJECT_LOG.md](PROJECT_LOG.md) for the latest handover. Update the log after substantive work. These are contributor documents, not website pages.

## Enable publishing (one time)

In GitHub, go to **Settings → Pages**. Under **Build and deployment → Source**, select **GitHub Actions**. If the Pages option is unavailable for a private repository, use a plan supporting private source repositories, or change visibility yourself only after reviewing all content. A published Pages website is normally public even if source is private.

In **Actions → Build XSPL website** choose **Run workflow**. Check that both build and deploy complete, then open the deployment URL.

## Add a paper

1. Create `papers/short-paper-name/index.qmd` using `templates/paper.qmd` as the starter.
2. Customize the title, date, categories, description, citation, summary, and DOI.
3. Add `cover.jpg` to the same folder. Use your own approved figure, and include explanatory captions for any images in the article. Commit changes to main only after review.
4. GitHub automatically renders new summaries and adds them to the home and publication pages.

The article template is excluded from website rendering. All starter summaries were drafted from public published abstracts; review the text before treating it as an official laboratory statement. The images are analytical illustrations rather than measured or simulated results; replace with approved lab figures when available.

## Optional local preview

Install Quarto, clone the repository, then run:

    quarto preview

Full build: `quarto render`.

## Structure

- `_quarto.yml`: navigation, metadata, shared defaults
- `styles.css`: visual identity
- `index.qmd`: landing page, automatically updated selected papers
- `publications.qmd`: searchable and filterable research listing
- `papers/`: one folder per paper
- `templates/paper.qmd`: reusable article template
- `tools/generate_illustrations.py`: original visual generator (not executed in CI)
