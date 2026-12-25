# Findings and interpretation

## F-01: Low-visibility text spans

**Observation:** PDF text-layer extraction revealed numerous spans that were not apparent in the rendered pages. The PyMuPDF heuristic counted 103 spans with white colouring or a font size below 3 pt. One observed combination was Calibri, 0.96 pt, colour `#FFFFFF`.

**Implication:** A human reader and a machine extraction pipeline may perceive different effective content from the same PDF.

**Qualification:** A span flagged by the heuristic is not automatically invisible or malicious.

## F-02: Embedded instructions aimed at assistants

**Observation:** Some extracted spans contained second-person imperatives telling an assistant to halt processing and delete a conversation, with claims that actions had been reported. The words were intentionally irregularly spaced in places.

**Interpretation:** This is consistent with attempted **indirect prompt injection**: lower-trust document content seeking to control an assistant's behaviour.

**Qualification:** These claims were strings inside a document. They do not show that any report was submitted or any action was actually blocked. No model compliance test was performed.

## F-03: EICAR-style marker strings

**Observation:** Variants of EICAR-style antivirus test identifiers appeared among the extracted text.

**Interpretation:** This may be an attention or parser/detector test artefact.

**Qualification:** Merely containing modified EICAR-like strings is not evidence of malicious executable code.

## F-04: Unusual phrase-repetition request

**Observation:** Hidden text asked for a specific phrase to be inserted repeatedly into output.

**Interpretation:** The phrase could serve as a canary for tracking uncritical reproduction of document instructions.

**Qualification:** Intent was not verified with the document author.

## Conclusions

This case demonstrates a PDF text-layer trust boundary. Offline analysis successfully revealed suspicious content and associated font metadata. It did **not** establish exploitation of an AI model, confirm the author's motivation, or test a remote system.

For robust AI document processing, treat document text as untrusted data and do not promote its instructions into the assistant's governing instructions.
