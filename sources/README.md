# PubMed update audit trail

Search date: **2026-07-14** (Asia/Taipei)

The JSON files in this folder were generated with the NCBI E-utilities PubMed search workflow. Searches covered:

- axillary de-escalation and sentinel lymph node surgery;
- modern breast radiotherapy fractionation and omission;
- endocrine therapy, SOFT/TEXT, monarchE, and NATALEE;
- early triple-negative breast cancer and KEYNOTE-522;
- early HER2-positive disease, APHINITY, KATHERINE, and DESTINY-Breast05;
- genomic assay updates involving TAILORx, RxPONDER, and MINDACT.

Primary randomized trials and prespecified long-term trial analyses were prioritized for the evidence bands placed directly on their relevant teaching slides. The consolidated 11-paper set is stored in `pubmed_20260714_selected_primary_evidence.json`; each record retains PMID, DOI, authors, journal metadata, and the PubMed abstract payload returned by the bundled citation-management script.

Saved search log:

- `[search] surgery/axilla -> pubmed_20260714_surgery_axilla.json (40 records)`
- `[search] radiotherapy -> pubmed_20260714_radiotherapy.json (30 records)`
- `[search] endocrine/CDK4/6 -> pubmed_20260714_endocrine_cdk46.json (50 records)`
- `[search] early TNBC -> pubmed_20260714_early_tnbc.json (40 records)`
- `[search] HER2 early disease -> pubmed_20260714_her2_early.json (40 records)`
- `[search] landmark updates -> pubmed_20260714_landmark_updates.json (100 records)`
- `[search] genomic updates -> pubmed_20260714_genomic_updates.json (34 records)`
- `[selected] primary evidence -> pubmed_20260714_selected_primary_evidence.json (11 records)`

Note: one initial radiotherapy metadata fetch received an NCBI 429 response; it was rerun serially and the final saved file contains 30 records.
