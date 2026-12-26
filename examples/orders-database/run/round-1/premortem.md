### PM-1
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

### PM-2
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

### PM-3
- finding: When the team went back, restoring the 12:00 backup erased every order taken on the new database since 12:30, roughly 1,150 for each hour and about 4,000 if the decision came at 16:00, breaking requirement 3.
- type: contradiction
- impact: high
- evidence: D | "The old database stops receiving orders."
- evidence: D | "If error rates pass 2%, we restore the backup from step 1 to the old database and send traffic back to it."
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- check: A rehearsed rollback that carries orders written to the new database back to the old one and reconciles the counts.
- question: How will orders taken after 12:30 get back to the old database if you roll back?

### PM-4
- finding: The only database engineer went off call at 14:00, so from then until the window ended at 16:00, and until Sunday 08:00, nobody was rostered to decide on or carry out a rollback.
- type: contradiction
- impact: high
- evidence: D | "The database engineer decides whether to go back."
- evidence: D | "A database engineer and an application engineer are on call for the whole window."
- evidence: S2 | "One database engineer is available on Saturday 14 November, 08:00 to 14:00. After 14:00 the next database engineer on the rota starts on Sunday at 08:00."
- check: A revised on-call rota naming a database engineer for the whole window and the hours after it.
- question: Who has the authority and the skill to go back after 14:00 on Saturday?

### PM-5
- finding: The move was scheduled into the busiest slot of the week on the belief that Saturday is quiet, so the pause and every fault hit about 1,150 orders an hour, against 35 an hour early on a Tuesday.
- type: contradiction
- impact: high
- evidence: D | "Saturday is our quiet day"
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- evidence: S7 | "| Tuesday | 35 | 580 |"
- check: The eight-week order volume table, confirmed against order counts for recent Saturdays.
- question: Why not move early on a weekday, such as Tuesday 03:00 to 07:00, when a database engineer can be rostered?

### PM-6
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
