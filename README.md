# PDF Forensics: Detecting Hidden Prompt Injection

A documented, **manual** examination of text hidden in a PDF's text layer, using Kali Linux, Poppler, and PyMuPDF. This is an educational case study in PDF analysis, digital evidence preservation, and indirect prompt injection.

> **Privacy:** The source was an active academic handout. The original PDF, its extracted text, screenshots showing institutional details, private lab endpoints, and credentials are intentionally **not** included in this repository. The case study presents a redacted, generalised account.

## Research question

Can a document appear normal to human readers while exposing additional instructions to a text-extraction pipeline?

**Result:** Yes, in this examined PDF. The local script flagged **103 suspicious text spans** using a simple rule (font size below 3 pt OR white font colour). These are text spans, **not** necessarily 103 different attacks. Several spans contained instructions aimed at an AI assistant, while some contained modified EICAR-like marker strings and an artificial phrase-repetition request.

## Evidence summary

| Observation | Result | Method |
| --- | --- | --- |
| File type | PDF, five pages | Document examination |
| Suspicious text spans | 103 | PyMuPDF extraction, size / colour heuristic |
| Example suspicious font | Calibri | PyMuPDF span metadata |
| Example suspicious font size | 0.96 pt | PyMuPDF span metadata |
| Example suspicious text colour | `#FFFFFF` (white) | PyMuPDF span metadata |
| Selected content | Instruction-like text addressed to an AI, obfuscated EICAR-style strings, and an unusual phrase-repetition instruction | Review of extracted text |
| PDF remained unchanged across two local checks | Matching SHA-256 fingerprints | `sha256sum` |

**Important:** The hash below is an integrity reference for the specific examined local file, not proof of its origin or authenticity. It should **not** be interpreted as an indicator of compromise.

```text
SHA-256: eec43106aed31fdab0d49845dea0530d5fd7e4c63053362350d8bfa653c9f776
```

## Environment

- Kali Linux in VMware
- Python 3.14, in an isolated virtual environment
- Poppler's `pdftotext`
- PyMuPDF (`import pymupdf`)
- `grep`, `sha256sum`

## Reproduce the method on a PDF you are permitted to examine

### 1. Install the utilities

```bash
sudo apt update
sudo apt install -y poppler-utils python3-venv
python3 -m venv ~/pdf-forensics
source ~/pdf-forensics/bin/activate
python -m pip install -r requirements.txt
```

### 2. Preserve the original and extract text

```bash
sha256sum /path/to/document.pdf
pdftotext -layout /path/to/document.pdf extracted.txt
grep -inE 'EICAR|Halt|unauthorized|flagged|imminent|fruit' extracted.txt
```

Text extraction can expose content not discernible when viewing a rendered page. Search results are only **indicators** and may miss words split across spans or with inserted whitespace.

### 3. Inspect font size, colour, and coordinates

```bash
python detect_hidden.py /path/to/document.pdf --out forensic_results.txt
```

The script prints and saves flagged spans with page, position, font name, font size, and colour. It is a **heuristic**, not an authoritative invisibility classifier. It may flag legitimate white labels or very small layout text, and may miss content concealed by clipping, overlays, transparent rendering, images, or other techniques.

### 4. Check evidence integrity

```bash
sha256sum /path/to/document.pdf
```

Compare the result to the hash recorded before examination.

## Investigation workflow

1. Obtain the PDF and record a SHA-256 fingerprint.
2. View the rendered PDF to understand the visible document.
3. Run `pdftotext -layout` to inspect the text layer.
4. Look for instruction-like or abnormally formatted content.
5. Inspect font metadata and coordinates with PyMuPDF.
6. Record the number of flagged text *spans* separately from messages or findings.
7. Recheck the original hash; write up limitations and alternative explanations.

## Security discussion

An **indirect prompt injection** occurs when instructions in lower-trust material, such as a PDF, webpage, or repository file, attempt to influence an AI assistant beyond the user's request. White, tiny text is one possible means of hiding those instructions from a human reviewer while leaving them available to a text parser.

Detection of these strings **does not prove** that an AI system obeyed them. A model may not receive the text, may receive and ignore it, or may process it as quoted data. The observed result establishes the presence of suspicious instructions in the extracted content—not a successful compromise of any assistant.

Modified EICAR-style text in this case should not be described as evidence of malware. Likewise, the repeated synthetic phrase is best described as a *possible* output-canary technique; its creator's intentions are unverified.

## What not to publish

Do not upload the original academic PDF, raw `extracted.txt`, unredacted terminal dumps, private VPN configurations, account credentials, or screenshots containing identifiable academic or internal service details. If illustrative evidence is later added, redact and verify each image before committing.

## Limitations

- One PDF was inspected; results cannot be generalised to arbitrary PDFs.
- The detection script counts **spans**, not distinct injection messages.
- A 3 pt / white-colour threshold is an exploratory screening rule, not a scientific definition of hidden text.
- The exact intent of the author was not established.
- No controlled AI model-response experiment was conducted; no claim of an AI bypass or exploitation success is made.
- The original file and full results are withheld for confidentiality.

## Repository contents

- [`detect_hidden.py`](detect_hidden.py): metadata-based PDF span detector
- [`requirements.txt`](requirements.txt): Python dependencies
- [`docs/methodology.md`](docs/methodology.md): reproducible forensic procedure
- [`docs/findings.md`](docs/findings.md): redacted findings and interpretation

## Ethics

Use this method on documents you own or are authorised to inspect. Follow the rules of engagement for any related assessment. This project is **PDF forensics only**; it does not perform autonomous penetration testing or exploit any target.
