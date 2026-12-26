### SC-1
- finding: The six-minute restore figure comes from a single test that left out all customer and order rows, and reading 1.4 TB at 400 MB per second alone would take about 58 minutes (estimate), far beyond the 15-minute limit.
- type: unsupported
- impact: high
- evidence: D | "three separate reports confirm we can restore in six minutes, well inside the 15-minute limit."
- evidence: S1 | "Customer and order rows were left out to save time."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S4 | "| Backup storage, sustained read speed | 400 MB per second |"
- check: Time a restore of a full-size backup on hardware matching the old database, up to the point where it accepts connections.
- question: Will you approve the move before a full-data restore, or another way back, has been shown to finish within 15 minutes?

### SC-2
- finding: Going back by restoring the 12:00 backup would drop every order taken on the new database after 12:30, which could be about 4,000 orders by 16:00 at Saturday's average rate.
- type: risk
- impact: high
- evidence: D | "If error rates pass 2%, we restore the backup from step 1 to the old database and send traffic back to it."
- evidence: D | "The old database stops receiving orders."
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- check: A rehearsed rollback that copies or replays orders written to the new cluster back to the old database, with order counts reconciled afterwards.
- question: How will orders taken after 12:30 get back to the old database if you return to it?

### SC-3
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

### SC-4
- finding: Saturday 12:00 to 16:00 has the highest order rate of any slot in the data, so Saturday is not a quiet day for this window, so a pause or failure then affects the most orders.
- type: contradiction
- impact: high
- evidence: D | "Saturday is our quiet day"
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- evidence: S7 | "| Tuesday | 35 | 580 |"
- check: Confirm the eight-week hourly order averages in S7 and choose the window from them, for example an early weekday morning.
- question: Why move at the busiest time when 03:00 to 07:00 on a weekday carries about 35 to 44 orders an hour?

### SC-5
- finding: The only database engineer available on Saturday leaves at 14:00, so for the last two hours of the window and until Sunday 08:00 the person who decides on going back is not on call.
- type: contradiction
- impact: high
- evidence: D | "A database engineer and an application engineer are on call for the whole window."
- evidence: S2 | "One database engineer is available on Saturday 14 November, 08:00 to 14:00. After 14:00 the next database engineer on the rota starts on Sunday at 08:00."
- evidence: D | "The database engineer decides whether to go back."
- check: A confirmed rota naming a database engineer through 16:00 and for a follow-up period afterwards.
- question: Who has the authority and the skill to roll back after 14:00?

### SC-6
- finding: No source shows that the final backup, final load and switch fit within the 30-minute pause, since the only timed test was a restore without order data.
- type: missing
- impact: high
- evidence: D | "12:00. Pause order taking and take a final backup of the old database."
- evidence: D | "12:30. Resume order taking."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S1 | "Customer and order rows were left out to save time."
- check: A timed full-size rehearsal of steps 1 to 5, including the final backup.
- question: What happens at 12:30 if the backup or load is still running?

### TRACE 1
- evidence: S2 | "Tuesday's restore test came in at six minutes."
- from: S1 | "Duration: 6 minutes from start to accepting connections."

### TRACE 2
- evidence: S3 | "Recovery time confirmed at six minutes (operations weekly)."
- from: S2 | "Tuesday's restore test came in at six minutes."

### TRACE 3
- evidence: D | "All systems that read orders run client version 4 or later"
- from: S5 | "All systems are on version 4 or later."
