# Export notes as PDF

Acme Notes lets you export a note as a portable document format (PDF) file. Use this when you need to share a note with someone who does not use the app.

## Before you begin

- You need an Acme Notes account.
- The note must be saved.

## Export a note

1. Open the note you want to export.
2. Select **Export**.
3. Select **PDF**.
4. Select **Save**. The file is saved to your **Downloads** folder.

To confirm the export worked, check that a file with a `.pdf` extension appears in **Downloads**.

Use `acme export --format pdf` in the command line to export a note without the app.

```bash
acme export --format pdf --id <note-id>
```

If the export fails, check that the note is saved and try again.
