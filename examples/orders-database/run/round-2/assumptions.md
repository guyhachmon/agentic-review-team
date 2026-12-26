### AS-R1
- on: SC-3
- move: support
- reason: The finding survives a check beyond the column: the partner connects directly to the database that step 4 stops feeding, so even with `ship_code` kept, its picking feed would get no new orders unless it is repointed and proven on the new cluster. It also asked to be told before anything changes, and the plan has no such step.
- evidence: D | "12:25. Send all reads and writes to the new cluster. The old database stops receiving orders."
- evidence: S6 | "Until then, please let us know before you change anything on your side."

### AS-R2
- on: SC-1
- move: challenge
- reason: The 58 minutes is not a floor, because it treats size on disk as the bytes a restore must read, and no source gives the backup's size or format (compression could shorten the read, index rebuilding could lengthen the restore). The six-minute figure is still unproven, but the real restore time is unknown; this applies equally to PM-2 and DA-1.
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"

### AS-R3
- on: DA-6
- move: challenge
- reason: The 58-minute comparison assumes the whole database is copied during the pause, but step 2 loads only the final changes, which implies the bulk is loaded beforehand. The full final backup in step 1 and the unmeasured duration remain open.
- evidence: D | "12:10. Load the final changes into the new cluster."
