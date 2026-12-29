---
name: spreadsheet-spec-builder
description: >-
  Turns a description of what a spreadsheet must track into a
  column plan, formula list, validation rules and a summary
  view, before anything is built. Use when the user wants to
  design a tracker, a register, a log or a dashboard and needs
  the structure and formulas specified.
metadata:
  version: "1.0"
  category: "documents"
---

# Spreadsheet Spec Builder

## When to use
The user describes a tracking need and wants a structure, a column
plan or formulas. Not for analysing an existing sheet's data, and
not for building the file itself unless the user asks.

## Inputs
Ask for anything missing, in one message:
- the questions the sheet must answer
- the rows the user will enter, and how often
- who else will use it, and how confident they are with formulas
- any existing sheet the user is replacing

## Procedure
1. Write the three questions the sheet must answer, in the order they
   matter.
2. Design one input table only. Every row is one record, every column
   is one field.
3. Name each column, state its type, whether it is required, and an
   example value.
4. Add a unique identifier column, even if the user thinks they do
   not need one.
5. Write the formulas as plain English first, then as spreadsheet
   syntax.
6. Add validation rules: allowed values, date formats, no blanks in
   required fields.
7. Design one summary view that answers the three questions, with no
   manual entry in it.
8. State what the sheet must never do: no merged cells, no colour as
   data, no totals inside the input table.

## Output format
The three questions, the input table specification as a table, the
formula list with plain English and syntax, the validation rules,
the summary view specification, and the anti-patterns list.

## Rules
- Never use merged cells, colour coding or blank rows as structure.
- Never put a total inside the input table.
- Never create more than one input table.
- Never write a formula the user cannot maintain. Prefer a simple
  formula and a helper column.
- Produce the specification only.

## Verification
Before returning, check that every question is answered by the
summary view, that every column has a type and a required flag,
and that every formula references columns that exist.

## Stop and ask
Stop and ask when the sheet is going to hold personal or financial
data about other people. Structure is not the only question then;
access and retention are.
