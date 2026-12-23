# Task 03 Methodology

## A. Search-engine OSINT
Use search operators only with the fictional lab domain or a domain explicitly authorized for the assessment:
- `site:example.test`
- `site:example.test filetype:pdf`
- `site:example.test intitle:portal`
- `site:example.test filetype:txt`

Record query, date, lab URL, observed content category, relevance, and verification status. Search results alone do not prove a vulnerability.

## B. Maltego transforms
Create a project for the fictional training persona. Seed it with `example.test` and connect only synthetic entities such as `portal.example.test` and `mail.example.test`. Export the graph image and label it as synthetic demonstration data.

## C. Recon-ng modules
Create a dedicated workspace (for example, `sentrycare_training`). Use approved offline/synthetic records or an explicitly controlled lab domain only. Record module names, source, date, output summary, and limitations. Do not harvest real people's contact details.

## Validation
Cross-check each finding, identify stale or duplicate data, retain minimal evidence, redact personal information, and record whether a finding is unique to one approach.
