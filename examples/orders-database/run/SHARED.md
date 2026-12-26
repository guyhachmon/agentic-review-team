# Shared file

Round 1 was written separately and sealed before this file existed.

## Documents

- G: goal.md
- D: draft.md
- S1: sources/S1-restore-test.md
- S2: sources/S2-operations-weekly.md
- S3: sources/S3-steering-update.md
- S4: sources/S4-storage-note.md
- S5: sources/S5-client-inventory.md
- S6: sources/S6-warehouse-email.md
- S7: sources/S7-order-volume.md

## Copied passages

Each of these repeats an earlier document. It adds no new evidence.

- S2 | "Tuesday's restore test came in at six minutes." comes from S1 | "Duration: 6 minutes from start to accepting connections."
- S3 | "Recovery time confirmed at six minutes (operations weekly)." comes from S2 | "Tuesday's restore test came in at six minutes."
- D | "All systems that read orders run client version 4 or later" comes from S5 | "All systems are on version 4 or later."

## Findings

### SC-1 (source-check)
- finding: The six-minute restore figure comes from a single test that left out all customer and order rows, and reading 1.4 TB at 400 MB per second alone would take about 58 minutes (estimate), far beyond the 15-minute limit.
- type: unsupported
- impact: high
- evidence: D | "three separate reports confirm we can restore in six minutes, well inside the 15-minute limit."
- evidence: S1 | "Customer and order rows were left out to save time."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S4 | "| Backup storage, sustained read speed | 400 MB per second |"
- check: Time a restore of a full-size backup on hardware matching the old database, up to the point where it accepts connections.
- question: Will you approve the move before a full-data restore, or another way back, has been shown to finish within 15 minutes?
  - **challenge** by assumptions (AS-R2): The 58 minutes is not a floor, because it treats size on disk as the bytes a restore must read, and no source gives the backup's size or format (compression could shorten the read, index rebuilding could lengthen the restore). The six-minute figure is still unproven, but the real restore time is unknown; this applies equally to PM-2 and DA-1. [S4: "| Orders database, size on disk | 1.4 TB |"]
  - **challenge** by premortem (PM-R2): The untested-restore point holds, but 58 minutes is not a reliable figure (this also affects PM-2 and DA-1), because 1.4 TB is the size on disk and no source gives the size of the backup. The old database also stops receiving orders, so sending traffic back to it may need no restore at all, though orders taken on the new cluster would still have to be copied over. [S4: "| Orders database, size on disk | 1.4 TB |"] [D: "The old database stops receiving orders."]
  - **challenge** by devils-advocate (DA-R5): The 58-minute estimate takes size on disk as the amount read from backup, but no document gives the backup's size, and compression or left-out indexes could make it much smaller. The six-minute test still says nothing about full-data restore time. [S4: "| Orders database, size on disk | 1.4 TB |"]

### SC-2 (source-check)
- finding: Going back by restoring the 12:00 backup would drop every order taken on the new database after 12:30, which could be about 4,000 orders by 16:00 at Saturday's average rate.
- type: risk
- impact: high
- evidence: D | "If error rates pass 2%, we restore the backup from step 1 to the old database and send traffic back to it."
- evidence: D | "The old database stops receiving orders."
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- check: A rehearsed rollback that copies or replays orders written to the new cluster back to the old database, with order counts reconciled afterwards.
- question: How will orders taken after 12:30 get back to the old database if you return to it?

### SC-3 (source-check)
- finding: The warehouse partner reads the database directly with client version 3, which needs `ship_code`, so removing the column would be expected to break the feed to its picking lines; the 2 August inventory predates the September connection and does not list it.
- type: outdated
- impact: high
- evidence: D | "All systems that read orders run client version 4 or later, so none of them needs `ship_code`."
- evidence: S5 | "Last updated 2 August."
- evidence: S5 | "Version 3 clients read the `ship_code` column."
- evidence: S6 | "We connected to your orders database directly in September. We're on client version 3 and plan to upgrade in the second half of January"
- evidence: S6 | "if it stops, nothing ships."
- check: List the clients actually connecting to the database from its connection logs, and test the version 3 client against the new table layout.
- question: Will you keep `ship_code` until the warehouse has upgraded, or postpone the move until then?
  - **support** by source-check (SC-R1): Keeping `ship_code` would not be enough: nothing shows the warehouse's unlisted direct connection will be repointed, so it could keep reading the old database and receive no new orders. The partner also asked to be told before any change, which covers the switch itself. [D: "12:25. Send all reads and writes to the new cluster. The old database stops receiving orders."] [S6: "Until then, please let us know before you change anything on your side."]
  - **support** by assumptions (AS-R1): The finding survives a check beyond the column: the partner connects directly to the database that step 4 stops feeding, so even with `ship_code` kept, its picking feed would get no new orders unless it is repointed and proven on the new cluster. It also asked to be told before anything changes, and the plan has no such step. [D: "12:25. Send all reads and writes to the new cluster. The old database stops receiving orders."] [S6: "Until then, please let us know before you change anything on your side."]

### SC-4 (source-check)
- finding: Saturday 12:00 to 16:00 has the highest order rate of any slot in the data, so Saturday is not a quiet day for this window, so a pause or failure then affects the most orders.
- type: contradiction
- impact: high
- evidence: D | "Saturday is our quiet day"
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- evidence: S7 | "| Tuesday | 35 | 580 |"
- check: Confirm the eight-week hourly order averages in S7 and choose the window from them, for example an early weekday morning.
- question: Why move at the busiest time when 03:00 to 07:00 on a weekday carries about 35 to 44 orders an hour?

### SC-5 (source-check)
- finding: The only database engineer available on Saturday leaves at 14:00, so for the last two hours of the window and until Sunday 08:00 the person who decides on going back is not on call.
- type: contradiction
- impact: high
- evidence: D | "A database engineer and an application engineer are on call for the whole window."
- evidence: S2 | "One database engineer is available on Saturday 14 November, 08:00 to 14:00. After 14:00 the next database engineer on the rota starts on Sunday at 08:00."
- evidence: D | "The database engineer decides whether to go back."
- check: A confirmed rota naming a database engineer through 16:00 and for a follow-up period afterwards.
- question: Who has the authority and the skill to roll back after 14:00?

### SC-6 (source-check)
- finding: No source shows that the final backup, final load and switch fit within the 30-minute pause, since the only timed test was a restore without order data.
- type: missing
- impact: high
- evidence: D | "12:00. Pause order taking and take a final backup of the old database."
- evidence: D | "12:30. Resume order taking."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S1 | "Customer and order rows were left out to save time."
- check: A timed full-size rehearsal of steps 1 to 5, including the final backup.
- question: What happens at 12:30 if the backup or load is still running?

### AS-1 (assumptions)
- finding: Going back by restoring the step 1 backup assumes no orders are taken on the new cluster, but order taking resumes at 12:30, so a rollback would erase every order placed since then.
- type: contradiction
- impact: high
- evidence: D | "we restore the backup from step 1 to the old database and send traffic back to it."
- evidence: D | "12:30. Resume order taking."
- evidence: G | "No order is lost, whether we stay on the new database or go back."
- check: A rehearsed rollback that places test orders on the new cluster, goes back, and confirms each one is on the old database.
- question: How will orders taken on the new cluster after 12:30 get back to the old database?

### AS-2 (assumptions)
- finding: The claim that rollback is proven rests on unnamed reports of a restore time, with nothing to show that they are independent tests at today's data size or that they include deciding to go back and redirecting traffic.
- type: unsupported
- impact: high
- evidence: D | "three separate reports confirm we can restore in six minutes"
- evidence: G | "If the move goes wrong, we are back on the old database within 15 minutes."
- check: The three reports, traced to their original test runs, and one timed end-to-end rollback from the decision to orders flowing on the old database.
- question: Has anyone timed the whole return to the old database, not only the restore, on a current full-size backup?

### AS-3 (assumptions)
- finding: The schedule fills the entire 30-minute limit and assumes every step finishes on time and correctly, with no measured durations, no data check before resuming and no abort point if a step overruns.
- type: risk
- impact: high
- evidence: D | "12:00. Pause order taking and take a final backup of the old database."
- evidence: D | "12:10. Load the final changes into the new cluster."
- evidence: G | "Order taking stops for no more than 30 minutes."
- check: A timed full rehearsal of steps 1 to 5 including a record-count and integrity check, with a stated latest time to abort.
- question: What happens if the load or a data check is not finished and passed by 12:30?

### AS-4 (assumptions)
- finding: Removing `ship_code` assumes that the client version proves no reader uses the column and that the list of readers is complete, including reports and jobs that run only on weekdays.
- type: unsupported
- impact: high
- evidence: D | "All systems that read orders run client version 4 or later, so none of them needs `ship_code`."
- evidence: D | "12:20. Remove the unused `ship_code` column as part of the new table layout."
- evidence: G | "Every system that reads orders today can still read them on Monday."
- check: An inventory of all readers and a search of their queries and database access logs for `ship_code`, covering at least a full week or a longer reporting cycle.
- question: Why remove the column during the move rather than later, after Monday's readers have run on the new cluster?

### AS-5 (assumptions)
- finding: The go-back rule assumes that failure shows up as an error rate above 2% before 16:00, so lost or wrong data, or a reader that breaks on Monday, would not trigger it and has no planned way back.
- type: missing
- impact: medium
- evidence: D | "If error rates pass 2%, we restore the backup"
- evidence: D | "12:30 to 16:00. Watch error rates. The database engineer decides whether to go back."
- check: A written list of go-back triggers covering order counts, data mismatches and reader failures, with an owner and a procedure for after 16:00.
- question: Who can decide to go back, and how, if the problem first appears on Monday?

### AS-6 (assumptions)
- finding: Pausing order taking is assumed to stop all changes to the orders database, but the plan says nothing about other writers such as status updates, cancellations or batch jobs.
- type: missing
- impact: medium
- evidence: D | "Pause order taking and take a final backup of the old database."
- evidence: D | "The old database stops receiving orders."
- check: A list of every process that writes to the orders database, or database logs showing no writes during a trial pause.
- question: What besides order taking writes to this database, and is all of it stopped before the final backup?

### PM-1 (premortem)
- finding: At 12:20 the team dropped `ship_code`, the warehouse partner's version 3 client (connected after the inventory was last updated) could no longer read its order feed, and picking and shipping stopped during the holiday peak, breaking requirement 4.
- type: contradiction
- impact: high
- evidence: D | "All systems that read orders run client version 4 or later, so none of them needs `ship_code`."
- evidence: S5 | "Last updated 2 August."
- evidence: S5 | "Version 3 clients read the `ship_code` column."
- evidence: S6 | "We connected to your orders database directly in September. We're on client version 3 and plan to upgrade in the second half of January, after the holiday peak."
- evidence: S6 | "The feed drives our picking lines, so if it stops, nothing ships."
- check: A list of the clients actually connected to the orders database, taken from its connection logs, with the client version of each.
- question: Will you keep `ship_code` until the warehouse partner has upgraded, and who will tell them about the move before it happens?
  - **support** by premortem (PM-R1): Keeping `ship_code` would not be enough, because the warehouse feed connects straight to the database and step 4 moves reads to the new cluster, with nothing showing the partner will be repointed. The partner also asked to be told before any change, and the plan has no step for that. [D: "12:25. Send all reads and writes to the new cluster."] [S6: "Until then, please let us know before you change anything on your side."]

### PM-2 (premortem)
- finding: Going back took about an hour or more instead of six minutes, because the only test left out customer and order rows and reading 1.4 TB at 400 MB per second alone takes about 58 minutes, far over the 15-minute limit in requirement 2.
- type: unsupported
- impact: high
- evidence: D | "rollback is proven: three separate reports confirm we can restore in six minutes"
- evidence: S1 | "Customer and order rows were left out to save time."
- evidence: S2 | "Tuesday's restore test came in at six minutes."
- evidence: S3 | "Recovery time confirmed at six minutes (operations weekly)."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S4 | "| Backup storage, sustained read speed | 400 MB per second |"
- check: A timed restore of a full copy onto hardware matching the old database; the three reports all trace back to the one partial test.
- question: Will you approve the move without a full restore test, given that the six-minute figure does not apply to the real database?
  - **challenge** by source-check (SC-R3): "About 58 minutes" treats size on disk as the number of bytes a restore must read, and no source gives the backup's size or format. It is an estimate that fails if the backup is much smaller (under about 360 GB could be read in 15 minutes), so the firm point is that no full restore has been timed; this also applies to SC-1 and DA-1. [S4: "| Orders database, size on disk | 1.4 TB |"] [S1: "Next: repeat with a full copy once we have the disk space."]

### PM-3 (premortem)
- finding: When the team went back, restoring the 12:00 backup erased every order taken on the new database since 12:30, roughly 1,150 for each hour and about 4,000 if the decision came at 16:00, breaking requirement 3.
- type: contradiction
- impact: high
- evidence: D | "The old database stops receiving orders."
- evidence: D | "If error rates pass 2%, we restore the backup from step 1 to the old database and send traffic back to it."
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- check: A rehearsed rollback that carries orders written to the new database back to the old one and reconciles the counts.
- question: How will orders taken after 12:30 get back to the old database if you roll back?

### PM-4 (premortem)
- finding: The only database engineer went off call at 14:00, so from then until the window ended at 16:00, and until Sunday 08:00, nobody was rostered to decide on or carry out a rollback.
- type: contradiction
- impact: high
- evidence: D | "The database engineer decides whether to go back."
- evidence: D | "A database engineer and an application engineer are on call for the whole window."
- evidence: S2 | "One database engineer is available on Saturday 14 November, 08:00 to 14:00. After 14:00 the next database engineer on the rota starts on Sunday at 08:00."
- check: A revised on-call rota naming a database engineer for the whole window and the hours after it.
- question: Who has the authority and the skill to go back after 14:00 on Saturday?

### PM-5 (premortem)
- finding: The move was scheduled into the busiest slot of the week on the belief that Saturday is quiet, so the pause and every fault hit about 1,150 orders an hour, against 35 an hour early on a Tuesday.
- type: contradiction
- impact: high
- evidence: D | "Saturday is our quiet day"
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- evidence: S7 | "| Tuesday | 35 | 580 |"
- check: The eight-week order volume table, confirmed against order counts for recent Saturdays.
- question: Why not move early on a weekday, such as Tuesday 03:00 to 07:00, when a database engineer can be rostered?
  - **challenge** by source-check (SC-R4): The table covers only two four-hour windows per day, so it cannot show this is the busiest slot of the week. It shows only that Saturday is the highest day in both windows measured. [S7: "| Day | 03:00 to 07:00 | 12:00 to 16:00 |"]
  - **challenge** by devils-advocate (DA-R4): The table gives only two four-hour windows per day, so it does not show that this is the busiest slot of the week. It does show that it is the busiest of those listed and that Saturday is not quiet in either window. [S7: "| Day | 03:00 to 07:00 | 12:00 to 16:00 |"]

### PM-6 (premortem)
- finding: The final backup of 1.4 TB overran its 10-minute slot and order taking stayed paused past 30 minutes, since finishing in time needs about 2.3 GB per second and no backup or load duration has been measured.
- type: missing
- impact: high
- evidence: D | "12:00. Pause order taking and take a final backup of the old database."
- evidence: D | "12:10. Load the final changes into the new cluster."
- evidence: D | "12:30. Resume order taking."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S1 | "Next: repeat with a full copy once we have the disk space."
- check: A timed full rehearsal of steps 1 to 5, including the backup write speed, which no document gives (the 400 MB per second figure is a read speed).
- question: What measurement shows that the backup, load and switch fit inside 30 minutes with any margin?
  - **challenge** by source-check (SC-R2): The 2.3 GB per second figure assumes all 1.4 TB is backed up and moved inside the pause, but the plan loads only "final changes", which suggests the bulk is loaded beforehand, and the final backup's type is not stated. The overrun is untested rather than shown, and the same limit applies to DA-6's 58-minute plain copy. [D: "12:10. Load the final changes into the new cluster."]
  - **challenge** by premortem (PM-R3): The 2.3 GB per second requirement assumes all 1.4 TB is moved during the pause, but step 2 loads only the final changes and the plan does not say the final backup is a full one (the same applies to the plain-copy estimate in DA-6). What still holds is that no backup, load or switch time has been measured. [D: "12:10. Load the final changes into the new cluster."]

### DA-1 (devils-advocate)
- finding: The six-minute figure offered as proof of rollback and recovery time comes from a restore with no customer or order rows, and reading the full 1.4 TB at 400 MB per second takes about 58 minutes, so a rollback that relies on restoring from backup would miss the 15-minute limit.
- type: contradiction
- impact: high
- evidence: S1 | "Contents: table structure and reference tables only. Customer and order rows were left out to save time."
- evidence: S2 | "Rollback is in good shape. Tuesday's restore test came in at six minutes."
- evidence: S3 | "Recovery time confirmed at six minutes (operations weekly)."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S4 | "| Backup storage, sustained read speed | 400 MB per second |"
- check: A written rollback method, rehearsed and timed end to end on a full-size copy.
- question: Will you approve the move without a timed full-size rollback showing 15 minutes or less?
  - **challenge** by devils-advocate (DA-R1): My rollback-time conclusion assumed a restore is needed, but the old database takes no orders after the switch and no step changes or removes it, so sending traffic back without restoring may be far quicker than 58 minutes. That holds only if the old database is kept intact, and orders taken on the new cluster would still have to be copied back. [D: "The old database stops receiving orders."]

### DA-2 (devils-advocate)
- finding: A warehouse system that is missing from the inventory reads the database directly on client version 3, which reads ship_code, and its owner does not plan to upgrade until late January, so nothing shows it will still work on Monday and, if its feed stops, nothing ships.
- type: contradiction
- impact: high
- evidence: S5 | "All systems are on version 4 or later. Version 3 clients read the `ship_code` column."
- evidence: S5 | "Last updated 2 August."
- evidence: S6 | "We connected to your orders database directly in September. We're on client version 3 and plan to upgrade in the second half of January, after the holiday peak."
- evidence: S6 | "The feed drives our picking lines, so if it stops, nothing ships."
- check: A connection log of every current client and version, plus a test of the warehouse feed against the new cluster.
- question: Has the warehouse partner been told of the date, and has its feed been proven against the new cluster?
  - **support** by devils-advocate (DA-R3): The partner asks for notice before any change and the plan includes none. Keeping `ship_code` would not be enough, because a direct connection left pointing at the old database would stop seeing new orders unless it is also moved to the new cluster. [S6: "Until then, please let us know before you change anything on your side."]

### DA-3 (devils-advocate)
- finding: The only database engineer leaves at 14:00, two hours before the window ends, and the next one starts on Sunday at 08:00, leaving 18 hours without database cover after a change that may need rolling back.
- type: risk
- impact: high
- evidence: S2 | "One database engineer is available on Saturday 14 November, 08:00 to 14:00. After 14:00 the next database engineer on the rota starts on Sunday at 08:00."
- check: A revised rota naming a database engineer through the window and the rest of the weekend.
- question: Who can carry out a rollback at 15:00 on Saturday or overnight?

### DA-4 (devils-advocate)
- finding: The window is the busiest of those listed, at 1,150 orders per hour against 60 early on Saturday and 35 early on Tuesday, so a 30-minute stop would turn away about 575 orders and every later problem would affect far more orders.
- type: risk
- impact: high
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- evidence: S7 | "| Tuesday | 35 | 580 |"
- check: A comparison of candidate windows using order volume and database engineer availability, such as a weekday 03:00 to 07:00.
- question: Why move at the Saturday peak when a window with about one thirtieth of the traffic exists?

### DA-5 (devils-advocate)
- finding: No source shows how orders taken on the new database would be carried back to the old one, so returning to it could lose them, about 1,150 for each hour of Saturday afternoon trading.
- type: missing
- impact: high
- evidence: S2 | "Rollback is in good shape. Tuesday's restore test came in at six minutes."
- evidence: S1 | "Next: repeat with a full copy once we have the disk space."
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- check: A rollback rehearsal that writes orders to the new database, goes back, and reconciles every order.
- question: How do orders accepted after the switch get back to the old database?

### DA-6 (devils-advocate)
- finding: No source gives the move method or a measured duration, so the 30-minute limit on stopping order taking is untested, and a plain copy at 400 MB per second (if that rate applied) would already take about 58 minutes.
- type: unsupported
- impact: medium
- evidence: S1 | "Next: repeat with a full copy once we have the disk space."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S4 | "| Backup storage, sustained read speed | 400 MB per second |"
- check: A full-size rehearsal of the actual move, timing the interval in which orders cannot be taken.
- question: How will the data get to the new cluster, and how long were orders stopped when that was rehearsed?
  - **challenge** by assumptions (AS-R3): The 58-minute comparison assumes the whole database is copied during the pause, but step 2 loads only the final changes, which implies the bulk is loaded beforehand. The full final backup in step 1 and the unmeasured duration remain open. [D: "12:10. Load the final changes into the new cluster."]
  - **challenge** by devils-advocate (DA-R2): The plan loads only the "final changes" at 12:10, which implies the bulk is copied beforehand, so the 58-minute full-copy estimate does not measure the pause. The pause is still untimed, including the final backup. [D: "12:10. Load the final changes into the new cluster."]
