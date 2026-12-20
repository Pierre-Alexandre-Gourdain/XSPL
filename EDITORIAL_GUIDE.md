# XSPL — Scientific and Editorial Guide

> Make the science attractive without simplifying away the physics. Make it accessible without sacrificing rigor. Let the visual beauty of scientific phenomena stimulate intellectual curiosity.

## 1. Editorial purpose

XSPL (eXtreme State Physics Laboratory) should feel like a scientific research magazine combined with an academic laboratory website, rather than a conventional professor's homepage or a publication list. It serves students, scientists, potential collaborators and curious readers. The scientific questions and physical phenomena should be central.

- Stimulate curiosity first; reward curiosity with deeper scientific understanding.
- Convey a research contribution accurately, not as promotion or hyperbole.
- Prefer the laboratory's genuine research figures, photographs and visualizations to generic imagery.
- Keep the site simple to maintain using Quarto and GitHub, as described in [AGENTS.md](AGENTS.md).

## 2. Three levels of reading

Design each substantial research article so readers can stop at a useful level of depth.

| Level | Approximate reading time | Content |
| --- | --- | --- |
| Curiosity | 30 seconds | Compelling scientific illustration, clear headline and a few sentences stating the question and central finding. |
| Understanding | 3 minutes | Scientific context, physical mechanism, approach, principal evidence and significance. |
| Technical depth | 10+ minutes, as warranted | Governing equations, definitions, assumptions, numerical or experimental methodology, quantitative evidence, limitations and references. |

These are editorial targets, not hard word counts. Do not pad a short result to fit them; do not hide important qualifications in a later section. Put a lead paragraph near the top so the main point is accessible immediately. Technical readers should be able to reach the details directly, with section headings and a table of contents when useful.

## 3. Tell a scientific story

A paper's journal structure is not necessarily its best web summary structure. Use [templates/paper.qmd](templates/paper.qmd) as a starter and adapt the reading order to the paper.

| Element | Scientific question it answers |
| --- | --- |
| Graphical abstract and headline | What phenomenon are we looking at? |
| In a nutshell | What question did the work address, and what was found? |
| Scientific context | Why is it important? |
| Research question | What was uncertain or unknown? |
| Physical mechanism | Which physics governs the phenomenon? |
| Approach | How was the work performed, and what assumptions were made? |
| Key results | What does the measured, simulated or analytical evidence establish? |
| Implications and limitations | What have we learned, in which regime, and what remains unresolved? |
| Original publication and references | Where can the reader verify or explore the work? |

Lead with the problem, not with the instrument or solver unless the instrument or algorithm is itself the scientific contribution. Preserve essential quantitative evidence and its qualifications close to the relevant claims. Use a concise, accessible voice without an artificial sequence of repetitive headings. Explain specialist vocabulary when it is introduced.

## 4. Titles, summaries and scientific status

Write public pages for students, researchers, prospective collaborators and other external visitors. Avoid addressing the site owner, referring to approvals or editorial imports, documenting verification workflows, discussing canonical entries or describing website-building decisions. Keep editorial work history in the contributor documents and project log. Preserve reader-relevant scientific limitations, source attribution, publication status and image provenance in natural, public-facing language.

- Use engaging headlines that express the scientific question or result, not clickbait. The headline may differ from the original journal title, which must remain in the citation.
- Prefer specific mechanisms and measurable findings to generic praise (e.g. avoid "groundbreaking" or "revolutionary").
- State whether the work is published, accepted, a preprint, an ongoing project, or an exploratory hypothesis, as applicable. Don't equate these categories.
- If preparing a summary from an abstract or partial document, explicitly identify that limitation. For a full technical article, inspect the authorized paper and relevant figures.
- Do not make an inference look like a measured result or a prediction look like a verified discovery.

Illustrative headline styles: "Where does the energy go in a magnetized plasma?", "What makes a magnetized plasma unstable?", "Following electromagnetic waves across multiple scales." Use actual results and scope, not assumptions based on these examples.

## 5. Figures as scientific communication

Aim for one strong visual at the top and additional meaningful illustrations as warranted. A substantial article could include a graphical abstract, an explanatory physical diagram, and one or more figures showing quantitative evidence. Quality and relevance matter more than quantity.

- Use our approved experimental photographs, model outputs, diagrams and published figures whenever available with the appropriate rights.
- A figure must support a scientific purpose: identify the phenomenon, illustrate the mechanism, explain the method, or provide evidence.
- Distinguish and label experimental data, simulations, analytical predictions, conceptual illustrations and AI-generated imagery. Never present an illustration as a scientific result.
- Keep real data faithful to the original. Do not fabricate or visually manipulate results; if a plot is recreated, verify data, transformation, calibration and labels against the source.
- Captions should explain what is shown, identify variables and units, indicate the relevant result or limitation, and attribute the source. Include legible labels, axes, legends and a color scale where applicable. Do not use color alone for critical distinctions.
- Crop a cover artistically when needed, but retain intact evidence and readable labels in the article itself. Provide meaningful alternative text; verify readability on mobile as well as desktop.
- For any figure whose rights are uncertain, link to the source rather than reproduce it. Do not commit sensitive files or unapproved manuscripts.
- Existing starter covers and hero art are explicitly analytical illustrations; replace them over time with owner-approved research imagery.

**Research-area covers (owner-confirmed):** Build each area’s signature image from the strongest scientifically representative data and figures in approved research papers. Select imagery for physical relevance, quality, legibility and distinctiveness—not merely visual spectacle or selectively favorable results. When original numerical or experimental data is available, replot it faithfully with consistent editorial styling and retain the physical meaning, units and scale; when only a published figure is available, use an authorized reproduction or a clearly attributed, appropriately permitted crop. Do not invent missing data or turn schematic art into evidence. Preserve the source paper/DOI, figure or dataset identifier, type of evidence, processing performed (if any), and permission/provenance in a record alongside the asset. For stylized covers, link to the full uncropped figure or source paper, with a readable caption identifying what is shown. If approved imagery is unavailable, leave the cover undecided or use a clearly labeled temporary illustration for review—never substitute a generic image as if it were laboratory data.

### Two distinct figure types (owner-confirmed)

- **Editorial figure:** A visually striking cover or graphical abstract that invites the reader into the subject. It may use an appropriate crop, composition or faithful re-rendering of authorized scientific data. Label the visual as editorial/illustrative when appropriate, record its provenance, and link to the original scientific figure or paper. Artistic choices must not create or distort a finding.
- **Scientific figure:** Preserve the full scientific content. Retain the relevant data, axes, units, legends, scales, uncertainty, annotations, comparison curves and essential panels; retain or verify the original caption and scientific interpretation. Do not crop away evidence, remove context, beautify a data trend, or rescale in a misleading manner. A redraw from the original data is acceptable only when it is scientifically equivalent, verified and correctly attributed. Use the original approved figure when a faithful redraw is not possible.

The two may originate from the same dataset. When both are useful, display the editorial visual prominently as an entry point and the complete scientific figure beside the discussion of the corresponding result. A striking editorial image is not a substitute for an intact scientific figure.

**AI-assisted editorial covers (owner-confirmed):** A restrained artistic interpretation of an actual research figure is acceptable for the bird’s-eye view. Keep the underlying scientific structure recognizable; use the AI chiefly for composition, color and visual unity. Do not ask it to fabricate quantitative curves, new structures or scientific conclusions. An AI-rendered image is not a faithful replot, even if based on a real figure: caption it explicitly as editorial art, identify any material geometry or color changes, and link the unmodified source. Review actual new images with the owner before using them. When fidelity is critical, use original verified numerical data instead.

**Core rule:** Never allow attractive imagery to be mistaken for quantitative or experimental evidence.

## 6. Mathematics must convey insight

Quarto supports LaTeX equations, MathJax and scientific references. Use them when an equation is a clearer description than prose alone.

Explain the role of each important term, define symbols and units, state the regime and assumptions, and identify the physical significance. Use the paper's verified equations; do not silently change notation or insert an approximation that the original work did not use. Do not display equations just for decorative complexity. Technical derivations may be optional deeper sections or notebooks when useful.

## 7. Research programs and publications

Maintain two complementary forms of organization.

- **Research programs** explain long-running scientific questions and link together papers, experiments, computational developments, models and open problems.
- **Publications** present individual contributions, linked to their original records (journal, preprint, thesis, technical report, etc.), with topic and publication metadata.
- Follow [RESEARCH_FRAMEWORK.md](RESEARCH_FRAMEWORK.md) for the approved five-area scientific taxonomy and classification decisions. Extreme States of Matter is not a separate research area: its former scope is merged into Laboratory Astrophysics. All five top-level areas are confirmed; review specific projects and paper classifications with the owner, and do not imply active laboratory programs without evidence and approval.
- Separate the chronological, searchable publication archive from selected featured stories. Promote a story for its scientific relevance or value to readers, not merely recency. The current automatic homepage listing is a useful default; change the technical implementation only when requested.

## 8. Visual identity and layout

Preserve the approved XSPL palette (navy #102337, ivory #f8f6f0, copper #b86f3c), restrained editorial styling, elegant serif headings and readable sans-serif body text. The visual language should communicate intellectual curiosity, scientific rigor and the beauty of extreme-state physics.

- Use large scientific visuals when they explain the story. Group related items, leave generous breathing room, and establish a clear hierarchy with typography.
- Give the central result the largest share of attention. Avoid generic stock photographs, redundant badges, decorative numbered labels, and excessive effects or animation.
- Keep homepage scanning easy. Prefer featured research, a coherent introduction, research themes and links to the wider archive; avoid an oversized CV or cluttered menu.
- Maintain a consistent article card layout, text sizes, navigation, topic labels and links. Preserve the native aspect ratio of scientific source figures and approved editorial covers. When using a fixed-aspect card, fit the entire image with `object-fit: contain` and a neutral background; never stretch, distort or crop a figure to fit the frame. If needed, add whitespace around an editorial composition rather than altering the underlying scientific geometry.
- Check responsive layout at desktop and mobile sizes, ensure readable text and scientific figures, sufficient contrast, meaningful links and images that load.
- Take inspiration from the clarity and editorial storytelling of good science magazines and journals, while maintaining an original XSPL identity.
- Do not redesign the approved website without the owner's agreement.

## 9. Scientific integrity and review

Before treating an article as ready to publish, confirm:

- [ ] Accurate paper title, authors, original citation, date, DOI or stable source; link to the original.
- [ ] Claims and numerical values directly supported by sources; distinguish findings, interpretation and speculation.
- [ ] Assumptions, models, uncertainty, regime of applicability and material limitations are stated where needed.
- [ ] Explain scientific findings at the appropriate depth; definitions, equations, units and notation checked.
- [ ] Images/data have provenance, permission, faithful representation, accurate captions and alternative text.
- [ ] The distinction between published results and exploratory work is explicit.
- [ ] Owner has reviewed the actual article and imagery and approved publication.
- [ ] Article metadata, website links, figures, equations and layout are validated; Quarto build and Pages deployment checked after publication.
- [ ] Development log updated with what changed, review status, verification and any remaining limitations.

## 10. Sustainable editorial workflow

1. Receive an authorized paper and its figures or links. Inspect the source and extract bibliographic metadata.
2. Prepare a draft summary in the three reading layers. Ask for clarification on interpretation or missing figures rather than inventing information.
3. Propose a featured image and article headline; present the scientific claims and visual provenance for the owner's review.
4. After approval, add the article using the existing Quarto template and metadata. Do not manually duplicate listings.
5. Verify the generated page and publication listings, report any unverified aspect, and append a concise handover entry in [PROJECT_LOG.md](PROJECT_LOG.md).

Treat this guide as a persistent editorial standard. Update it when the owner explicitly changes the editorial philosophy; handle operational rules in [AGENTS.md](AGENTS.md).
