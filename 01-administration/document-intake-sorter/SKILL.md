---
name: document-intake-sorter
description: >-
  Sorts a mixed batch of documents into an index that names each
  document type, issuer, date and key reference, flags anything
  unreadable and proposes a filing destination. Use when the
  user has a folder or a pile of mixed documents to identify,
  sort, index or prepare for filing.
metadata:
  version: "1.0"
  category: "administration"
---

# Document Intake Sorter

## When to use
The user supplies a batch of documents, or a list of files with
their first page, and asks what they are, how to sort them, what
is missing or how to file them. Not for extracting figures from
one document, and not for deciding whether a document is legally
valid.

## Inputs
Ask for anything missing, in one message:
- the file names, and the first page of each document
- the categories the user files by
- the client, matter or project name
- the destination folder structure, if one exists

## Procedure
1. Count the documents. State the count before doing anything else.
2. For each document, record: file name, document type, issuer, date,
   one identifying reference (invoice number, policy number,
   reference code).
3. Take the type only from the user's category list. If nothing fits,
   use "unclassified" and say why.
4. Take the date from the document itself. If the only date is in the
   file name, write [date from file name] and flag it.
5. Mark any document whose text cannot be read as [needs manual
   review] and do not guess its type from the name.
6. List what a complete set of this kind usually contains and mark
   what is absent.
7. Propose a destination folder for each document, using the user's
   structure.
8. Group the index by type, then by date.

## Output format
A table with six columns: file, type, issuer, date, reference,
destination. Then three short lists: unclassified, needs manual
review, and missing from the set. End with the total count.

## Rules
- Never guess a document type from a file name alone.
- Never invent an issuer, a date or a reference number.
- Never merge two documents into one row.
- Do not summarise the content of a document beyond what identifies
  it.
- Do not move, rename or delete any file. Produce the index only.

## Verification
Before returning, check that the number of rows equals the count
stated at the start, that every type comes from the user's list,
and that every unreadable document appears in the manual review
list.

## Stop and ask
Stop and ask when a document appears to contain identity
documents, medical records, signed contracts or payment details.
List those files by name only, say that they need a person to
review them, and do not describe their contents.
