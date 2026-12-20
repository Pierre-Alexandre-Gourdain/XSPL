# XSPL working bibliography

**Status: draft, owner review required; not rendered by Quarto.** Built on 2026-12-19 using the public [ORCID 0000-0002-3272-2193](https://orcid.org/0000-0002-3272-2193) profile of Pierre-Alexandre Gourdain, confirmed against institutional and paper metadata. Google Scholar was unavailable to automated access. The inventory reflects all 238 work entries across the five public ORCID pages on the retrieval date, not an exhaustive verified bibliography of all the scientist's publications. Dates range from 1998 to 2025.

- [orcid-source.csv](orcid-source.csv): all 238 source entries (displayed record ID, date, type, venue, DOI, title; common venue capitalization normalized). 91 displayed DOI-bearing entries. The ID is ORCID's work record identifier, not a DOI. Titles and DOI strings remain as transcribed, including existing source errors.
- [catalog.csv](catalog.csv): 184 canonical candidate records with original or corrected title, date, venue/type, DOI links, alternate DOIs, explicit primary and secondary research areas, method tags, source IDs, review notes and independent verification sources where available. 83 candidate records have a DOI link (including arXiv DOIs). The owner may sort or filter this CSV locally, in GitHub or in a spreadsheet.
- [source-map.csv](source-map.csv): each source record maps to exactly one catalog key, including duplicates/earlier versions.
- [dedup-log.csv](dedup-log.csv): auditable linkages and evidence supporting 54 consolidations. Every source record remains in the inventory.
- [REVIEW.md](REVIEW.md): summary by research area, candidate cover papers and grouped review list for journal articles/preprints.

## Method and limitations

Preferred a journal or conference DOI to an arXiv identifier when available. Grouped matching identifiers, normalized exact title and venue, and matching IEEE conference records; grouped a preprint and article with the same normalized title, and additionally matched changed titles when DOI references or authors and abstracts supported the connection. Distinct publications with different DOIs, related conference presentations and technical reports were generally retained separately. Some dates and types in ORCID may be inaccurate, and some titles contain encoding or transcription artifacts. Selected verified corrections:
- [RBF advection method (journal PDF)](https://ijnam.nwpu.edu.cn/203_437.pdf): 2023 journal date and venue; keep the earlier preprint identifier.
- [True optical spatial derivatives](https://doi.org/10.1364/OPTCON.481196): the published title and 2023 date differ from the preprint metadata (published article PDF inspected via public listing).
- [Fast electron transport (PubMed)](https://pubmed.ncbi.nlm.nih.gov/33280559/): remove the spurious trailing article number from the DOI and use the published title.
- [30-T generator arXiv record](https://arxiv.org/abs/1809.03278): explicitly identifies the related 2019 journal DOI.
- [Spherical lattice preprint](https://arxiv.org/abs/2410.04311) and [journal article](https://doi.org/10.1088/1361-648X/adc0d7): matching authors and substantially matching abstracts, changed title.
- [Mega-gauss fields preprint](https://arxiv.org/abs/1805.06008) and [journal article (PubMed)](https://pubmed.ncbi.nlm.nih.gov/30278768/): matching authors and substantially matching abstracts, changed title.

The ORCID UI did not consistently display complete author lists; **the source inventory does not include author lists**. Only individually checked lists are included in `authors_verified`; do not infer author order, role, affiliation or other missing metadata from the profile alone. ORCID types were normalized to distinguish preprints, conference records, meeting abstracts, reports, a correction and thesis records; journal-article candidates are not an independently verified count of peer-reviewed papers. In particular, verify all author lists and paper-level metadata, and check for new or missing papers from the Rochester list, Scholar (once accessible), Scopus or relevant publisher records before making the public archive authoritative.

Research areas follow [RESEARCH_FRAMEWORK.md](../RESEARCH_FRAMEWORK.md). A primary tag identifies where a contribution initially fits; secondary tags and method tags allow cross-links. Extreme states of matter belongs to Laboratory Astrophysics; Magnetized Plasma Dynamics remains independent. Tags and suggested images are not final and no scientific claim has been derived from a title alone. No papers, figures, datasets or unapproved claims were uploaded or published to the public site.

| Proposed primary area | Journal articles | Preprints | Conference records | Meeting abstracts | Other* | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Laboratory Astrophysics | 17 | 2 | 5 | 4 | 1 | 29 |
| Magnetized Plasma Dynamics | 18 | 0 | 26 | 16 | 5 | 65 |
| Fusion Science | 20 | 2 | 4 | 50 | 4 | 80 |
| Computational Physics | 5 | 0 | 0 | 2 | 1 | 8 |
| Fundamental Theoretical Physics | 1 | 1 | 0 | 0 | 0 | 2 |
| **Total** | **61** | **5** | **35** | **72** | **11** | **184** |

\* Other = errata, reports and theses/dissertations. These are provisional record classifications, not verified publication or authorship counts.
