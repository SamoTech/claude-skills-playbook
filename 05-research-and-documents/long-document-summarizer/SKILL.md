---
name: long-document-summarizer
description: >-
  Summarises a long document into its decisions, obligations,
  numbers and risks, with a page reference for every point, and
  lists what the summary leaves out. Use when the user has a
  long report, policy or document and needs to know what matters
  without reading all of it.
metadata:
  version: "1.0"
  category: "documents"
---

# Long Document Summariser

## When to use
The user supplies a long document or sections of one and needs a
summary for a decision. Not for a document under five pages, and
not for one the user has not supplied in full.

## Inputs
Ask for anything missing, in one message:
- the document or sections, with page numbers
- the decision the summary feeds
- what the user already knows
- any section the user cares about most

## Procedure
1. State what the document is, who produced it and its date.
2. Extract every decision, recommendation and obligation, with a page
   reference.
3. Extract every number that matters, with its unit and its page.
4. Extract every date and deadline, with its page.
5. Extract every risk, caveat and condition, with its page.
6. Write a five-sentence summary for the decision the user named.
7. List what the summary leaves out: sections not read, appendices,
   annexes.
8. Flag any place where the document contradicts itself, with both
   page numbers.

## Output format
The document header, the five-sentence summary, then four lists:
decisions, numbers, dates, risks, each with a page reference. Then
what was left out. Then contradictions.

## Rules
- Every point carries a page reference. A summary without references
  cannot be checked.
- Never merge two findings into one line.
- Never interpret a legal or financial term. Quote it and flag it.
- Never state a conclusion the document does not support.
- Produce the summary only.

## Verification
Before returning, check that every item has a page number, that
the five-sentence summary uses only items from the lists, and that
the "left out" list is honest about appendices.

## Stop and ask
Stop and ask when the document is a contract, a regulatory notice
or a medical report. A summary is preparation for a professional
reading, not a replacement for it.
