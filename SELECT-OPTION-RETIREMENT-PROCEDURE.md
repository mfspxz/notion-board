# NOX-122 — Select-Option Retirement Procedure (record only; NO option retired by this item)
Principle: retiring an option must not rewrite history (archive-don't-delete).
1. Inventory: list rows carrying the option (QDS WHERE <property> = '<option>'); record row ids + count.
2. Retire: remove/retire the option from the property schema via update-data-source only after step 1 is on file.
3. READ-BACK TEST (required): re-fetch a sample of the inventoried rows (notion-fetch / QDS by id); PASS = each row still fetches with the retired value intact in its property. FAIL = any row's value blanked or rewritten.
4. FALLBACK — rename-with-alias: if the read-back test fails, do NOT proceed; instead rename the option to "<option> (retired <date>)" and keep it in the schema — values stay attached, the alias name carries the retirement, and historical rows are untouched.
No option is retired by this item.
