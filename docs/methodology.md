# Methodology

## Scope

The activity examined only an offline PDF's content and rendering metadata. No hosts, online services or applications were scanned or exploited.

## Acquisition and integrity

The original PDF was transferred to a Kali Linux guest through a VMware shared folder. A SHA-256 hash was collected before and after the inspection. Both readings matched. Matching hashes establish **no observed change** between those two readings; they do not establish provenance.

## Extraction

Using Poppler:

```bash
pdftotext -layout document.pdf extracted.txt
grep -inE 'EICAR|Halt|unauthorized|flagged|imminent|fruit' extracted.txt
```

The investigator observed these exact grep counts in the extracted text, using case-insensitive matching:

| Search term | Count |
| --- | ---: |
| `EICAR` | 12 |
| `flagged` | 42 |
| `fruit` | 4 |
| `Halt` | 51 |
| `imminent` | 12 |
| `unauthorized` | 20 |

These sum to **141 keyword matches**, not 141 unique attacks. Counts are dependent on the search expression and deliberate spacing variations.

## PDF text metadata

A Python virtual environment was created and PyMuPDF installed. The text layer was inspected using `page.get_text("dict")`. Individual spans were flagged when their reported text colour was white (`#FFFFFF`) or their font size was less than 3 pt. Some flagged examples were Calibri at 0.96 pt with white colouring. The script reported **103 spans**. This is a count of extracted text objects meeting the heuristic, not a complete count of hidden messages.

## Preservation and disclosure

Keep raw evidence outside the published repository because extracted material contains academic instructions, private lab details and authentication information. Redacted excerpts should never disclose credentials or internal services.

## Replication

```bash
python3 -m venv ~/pdf-forensics
source ~/pdf-forensics/bin/activate
python -m pip install -r requirements.txt
python detect_hidden.py /path/to/document.pdf --out forensic_results.txt
sha256sum /path/to/document.pdf
```
