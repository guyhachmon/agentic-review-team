# Review report

Prepared by AI reviewers. **Status: waiting for a human decision.**

| Finding | Impact | Verdict | Raised separately by | Documents cited | Independent sources |
| --- | --- | --- | --- | --- | --- |
| F1. Going back as written, by restoring the 12:00 backup, would lose the orders taken on the new cluster after 12:30. | high | stands | 4 of 4 | 3 | 2 |
| F2. The warehouse partner reads the database directly with a client version that needs `ship_code`, which the plan removes. | high | stands | 4 of 4 | 2 | 2 |
| F3. Nothing shows you can be back on the old database within 15 minutes. | high | stands | 4 of 4 | 4 | 2 |
| F4. The database engineer, who decides whether to go back, is only available until 14:00. | high | stands | 3 of 4 | 1 | 1 |
| F5. Nothing shows the pause will stay within 30 minutes. | high | stands | 4 of 4 | 2 | 2 |
| F6. Saturday is not a quiet day, and 12:00 to 16:00 on Saturday is the busiest period in the order table. | high | stands | 3 of 4 | 1 | 1 |
| F7. The only stated reason to go back is an error rate above 2%. | medium | stands | 1 of 4 | 0 | 0 |
| F8. The plan does not say whether anything besides order taking writes to the database during the pause. | medium | open | 1 of 4 | 0 | 0 |

Reviewers raising a point separately shows it is easy to see. Independent sources show how much evidence stands behind it. 0 means it rests on the goal and the draft alone.

## Repeated, not confirmed

- S2, "Tuesday's restore test came in at six minutes.", repeats S1, "Duration: 6 minutes from start to accepting connections."
- S3, "Recovery time confirmed at six minutes (operations weekly).", repeats S2, "Tuesday's restore test came in at six minutes."
- D, "All systems that read orders run client version 4 or later", repeats S5, "All systems are on version 4 or later."

## F1. Going back as written, by restoring the 12:00 backup, would lose the orders taken on the new cluster after 12:30.

Order taking resumes on the new cluster at 12:30, the backup was taken at 12:00, and no step carries later orders back, which breaks requirement 3. At the Saturday average of 1,150 an hour, a return at 16:00 would put about 4,000 orders at risk.

- G: "No order is lost, whether we stay on the new database or go back."
- D: "If error rates pass 2%, we restore the backup from step 1 to the old database and send traffic back to it."
- D: "The old database stops receiving orders."
- D: "12:30. Resume order taking."
- S1: "Next: repeat with a full copy once we have the disk space."
- S2: "Rollback is in good shape. Tuesday's restore test came in at six minutes."
- S7: "| Saturday | 60 | 1,150 |"

**Settle it:** Rehearse a return that places test orders on the new cluster, goes back, and finds every one on the old database.

**Decide:** How will orders taken after 12:30 get back to the old database?

## F2. The warehouse partner reads the database directly with a client version that needs `ship_code`, which the plan removes.

The partner connected in September on version 3, after the 2 August inventory the plan relies on, and says nothing ships if its feed stops. Keeping the column would not be enough: the plan shows no step to repoint this connection or give the notice the partner asked for, and whether other unlisted readers exist is unknown.

- G: "Every system that reads orders today can still read them on Monday."
- D: "All systems that read orders run client version 4 or later, so none of them needs `ship_code`."
- D: "12:25. Send all reads and writes to the new cluster. The old database stops receiving orders."
- D: "12:20. Remove the unused `ship_code` column as part of the new table layout."
- S5: "All systems are on version 4 or later. Version 3 clients read the `ship_code` column."
- S5: "Last updated 2 August."
- S6: "We connected to your orders database directly in September. We're on client version 3 and plan to upgrade in the second half of January, after the holiday peak."
- S6: "Until then, please let us know before you change anything on your side."
- S6: "The feed drives our picking lines, so if it stops, nothing ships."

**Settle it:** List every client in the connection logs, including weekday-only jobs, and test the warehouse feed against the new cluster.

**Decide:** Will you keep `ship_code` and move the warehouse connection with its agreement, or wait until it has upgraded?

## F3. Nothing shows you can be back on the old database within 15 minutes.

The "three reports" are one test (the weekly note repeats it and the steering update cites the weekly note), and it left out all customer and order rows. The real time is unknown: about 58 minutes assumes 1.4 TB on disk must all be read at 400 MB per second, the backup's size is not given, and returning to an untouched old database might need no restore.

- G: "If the move goes wrong, we are back on the old database within 15 minutes."
- D: "three separate reports confirm we can restore in six minutes, well inside the 15-minute limit."
- D: "rollback is proven: three separate reports confirm we can restore in six minutes"
- S1: "Contents: table structure and reference tables only. Customer and order rows were left out to save time."
- S2: "Rollback is in good shape. Tuesday's restore test came in at six minutes."
- S3: "Recovery time confirmed at six minutes (operations weekly)."
- S4: "| Backup storage, sustained read speed | 400 MB per second |"
- S4: "| Orders database, size on disk | 1.4 TB |"
- Challenged by source-check: "About 58 minutes" treats size on disk as the number of bytes a restore must read, and no source gives the backup's size or format. It is an estimate that fails if the backup is much smaller (under about 360 GB could be read in 15 minutes), so the firm point is that no full restore has been timed; this also applies to SC-1 and DA-1.
- Challenged by assumptions: The 58 minutes is not a floor, because it treats size on disk as the bytes a restore must read, and no source gives the backup's size or format (compression could shorten the read, index rebuilding could lengthen the restore). The six-minute figure is still unproven, but the real restore time is unknown; this applies equally to PM-2 and DA-1.
- Challenged by premortem: The untested-restore point holds, but 58 minutes is not a reliable figure (this also affects PM-2 and DA-1), because 1.4 TB is the size on disk and no source gives the size of the backup. The old database also stops receiving orders, so sending traffic back to it may need no restore at all, though orders taken on the new cluster would still have to be copied over.
- Challenged by devils-advocate: My rollback-time conclusion assumed a restore is needed, but the old database takes no orders after the switch and no step changes or removes it, so sending traffic back without restoring may be far quicker than 58 minutes. That holds only if the old database is kept intact, and orders taken on the new cluster would still have to be copied back.
- Challenged by devils-advocate: The 58-minute estimate takes size on disk as the amount read from backup, but no document gives the backup's size, and compression or left-out indexes could make it much smaller. The six-minute test still says nothing about full-data restore time.

**Settle it:** Time the whole return, from the decision to orders flowing on the old database, at full data size and by the method you intend to use.

**Decide:** Will you approve the move before a full-size return has been timed at 15 minutes or less?

## F4. The database engineer, who decides whether to go back, is only available until 14:00.

The plan says a database engineer is on call for the whole 12:00 to 16:00 window, but the rota note says the one available leaves at 14:00 and the next starts Sunday at 08:00. No later rota change appears in the documents.

- D: "A database engineer and an application engineer are on call for the whole window."
- D: "The database engineer decides whether to go back."
- S2: "One database engineer is available on Saturday 14 November, 08:00 to 14:00. After 14:00 the next database engineer on the rota starts on Sunday at 08:00."

**Settle it:** A confirmed rota naming a database engineer through 16:00 and for the hours after it.

**Decide:** Who can decide and carry out a return after 14:00?

## F5. Nothing shows the pause will stay within 30 minutes.

The steps fill all 30 minutes, with no measured backup, load or switch time, no data check before resuming and no point at which to abort. An actual overrun is not shown: estimates of 2.3 GB per second or 58 minutes assume all the data moves during the pause, while step 2 loads only the final changes.

- G: "Order taking stops for no more than 30 minutes."
- D: "12:00. Pause order taking and take a final backup of the old database."
- D: "12:10. Load the final changes into the new cluster."
- D: "12:30. Resume order taking."
- S1: "Next: repeat with a full copy once we have the disk space."
- S1: "Customer and order rows were left out to save time."
- S4: "| Backup storage, sustained read speed | 400 MB per second |"
- S4: "| Orders database, size on disk | 1.4 TB |"
- Challenged by source-check: The 2.3 GB per second figure assumes all 1.4 TB is backed up and moved inside the pause, but the plan loads only "final changes", which suggests the bulk is loaded beforehand, and the final backup's type is not stated. The overrun is untested rather than shown, and the same limit applies to DA-6's 58-minute plain copy.
- Challenged by assumptions: The 58-minute comparison assumes the whole database is copied during the pause, but step 2 loads only the final changes, which implies the bulk is loaded beforehand. The full final backup in step 1 and the unmeasured duration remain open.
- Challenged by premortem: The 2.3 GB per second requirement assumes all 1.4 TB is moved during the pause, but step 2 loads only the final changes and the plan does not say the final backup is a full one (the same applies to the plain-copy estimate in DA-6). What still holds is that no backup, load or switch time has been measured.
- Challenged by devils-advocate: The plan loads only the "final changes" at 12:10, which implies the bulk is copied beforehand, so the 58-minute full-copy estimate does not measure the pause. The pause is still untimed, including the final backup.

**Settle it:** A timed full-size rehearsal of steps 1 to 5, including the final backup and a record-count check.

**Decide:** What happens if the load or the data check has not passed by 12:30?

## F6. Saturday is not a quiet day, and 12:00 to 16:00 on Saturday is the busiest period in the order table.

Saturday averages 1,150 orders an hour in this window, more than any other figure in the table, and is also the highest day from 03:00 to 07:00. The table covers only those two windows, so it does not show the busiest time of the whole week.

- D: "Saturday is our quiet day"
- S7: "| Saturday | 60 | 1,150 |"
- S7: "| Tuesday | 35 | 580 |"
- Challenged by source-check: The table covers only two four-hour windows per day, so it cannot show this is the busiest slot of the week. It shows only that Saturday is the highest day in both windows measured.
- Challenged by devils-advocate: The table gives only two four-hour windows per day, so it does not show that this is the busiest slot of the week. It does show that it is the busiest of those listed and that Saturday is not quiet in either window.

**Settle it:** Compare candidate windows using hourly order counts and database engineer availability.

**Decide:** Why not move in an early weekday window, about 35 to 44 orders an hour, if an engineer can be rostered then?

## F7. The only stated reason to go back is an error rate above 2%.

Lost or wrong data, or a system that cannot read on Monday, need not raise that rate. Monitoring is listed only until 16:00, and the plan does not say who acts on a problem found later.

- D: "12:30 to 16:00. Watch error rates. The database engineer decides whether to go back."
- D: "If error rates pass 2%, we restore the backup"

**Settle it:** A written list of reasons to go back, including order count mismatches and reader failures, with an owner for after 16:00.

**Decide:** Who can decide to go back if the problem first appears on Monday?

## F8. The plan does not say whether anything besides order taking writes to the database during the pause.

Step 1 pauses only order taking, but no document shows whether status updates, cancellations or batch jobs exist and would keep writing. If they do, changes could be missed by the final backup or load.

- D: "Pause order taking and take a final backup of the old database."
- D: "The old database stops receiving orders."

**Settle it:** List every process that writes to the database, or check its logs during a trial pause.

**Decide:** What else writes to this database, and will all of it be stopped before the final backup?

## Human decision

- Decision:
- Decided by:
- Date:
- Reasons and conditions:
- Review again if:

## Documents

- S1: 01-restore-test.md
- S2: 02-operations-weekly.md
- S3: 03-steering-update.md
- S4: 04-storage-note.md
- S5: 05-client-inventory.md
- S6: 06-warehouse-email.md
- S7: 07-order-volume.md
