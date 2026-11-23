# SBII source and construction reference

Alessandro Chiari, Czech National Bank. Documentation of the 23 November 2026 release candidate.

## Start here

Open `index.html` locally to search by country and follow source links, or use the bookmarks in `SBII_Source_and_Construction_Handbook.pdf`. The complete PDF is a reference volume, not an article intended for sequential reading. Markdown and JSON country dossiers are in `countries/`.

The scope is 31 countries over 2010-2025. Both legal-form versions are documented. The corporate-compatible index has 496 complete country-years; the broader version has 471 complete and 25 unresolved scores. This documentation does not certify the incomplete 2007-2009 research extension.

## Audit one point

1. Filter `annual_score_trace.csv` by `iso3`, `year`, `scope` and `component`. Read the score, exact calculation, contribution and evidence status. For complete years, six contributions sum to the index.
2. Follow `parameter_records` to `parameter_audit.csv` for corporate inputs, or to the identified country-year in the parent package's `inputs_broader.csv` for broader-menu inputs. The country dossier also shows eligible legal forms and selected additional ceilings from the saved annual context.
3. Match each `source_key` to `source_catalogue.csv` or `sources.html`. Read the saved title, locator and historical access date. `source_uses.csv` retains the links to input records, machine rules and supporting reviews.
4. For administrative scores, inspect `inputs_audit_rules.csv` and the joint-test explanation. A turnover threshold alone is not enough to reconstruct a multi-criterion audit rule.
5. Inspect any unresolved point, scoped absence or continuity inference rather than treating a filled numerical record as independently verified law for that year.

`source_keys` identify exact URLs, not canonical editions of legal documents. One URL can have several locators and uses. A source bundle is not an assertion that each source individually proves every claim in the bundle.

## What is preserved

The documentation records the raw input and unit, eligible population, retained or excluded regime, annual applicability, source bundle, interpretation, conversion and normalization, component weight and final contribution. Shared rules explain the fixed EUR1 million reference, fixed currency conversion, corporate-rate scaling, joint audit tests, binary availability flags and equal aggregation. Cross-country comparability is procedural; equal scores do not imply equal fiscal costs or actual eligibility.

The original evidence-status strings are retained. `observed` or `verified` labels refer to the scope specified in the original note; they are not a new assurance from this documentation. Labels containing `continuity` describe temporal inference. Scoped absence concerns the defined population and policy margin, not the absence of all business support. `not_applicable` may indicate a legally absent size limb or unavailable regime; it must not be substituted for an unknown required input.

Candidate spells and supporting review history can predate later adjudication. Current released inputs take precedence. In particular, Denmark and Netherlands employer-charge corrections must not be reversed using older zero-coding notes.

## Coverage versus evidence completeness

Every annual parameter and component record has a source bundle. All finite released component scores are reproduced to an absolute tolerance of 1e-12. This establishes arithmetic traceability, not independent legal validity.

The catalogue includes 941 cited URLs, including supporting reviews and excluded candidates. Of these, 146 lack at least one saved title, locator or recorded access date; see `metadata_gaps.csv`. No missing detail was invented and no new web retrieval was performed for this reference. The original legal documents remain with their publishers and are not redistributed.

## Reproduction

From the package root:

```sh
python -m pip install -r requirements-documentation.txt
python build_documentation.py
python render_documentation_pdf.py
```

The generator uses saved metadata in `documentation_inputs/`. That folder preserves provenance and source-file hashes. Annual scores and the existing index manifest remain unchanged. The PDF renderer uses embedded DejaVu fonts when available, with standard PDF fonts as a fallback.
