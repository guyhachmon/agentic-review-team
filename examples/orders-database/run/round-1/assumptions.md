### AS-1
- finding: Going back by restoring the step 1 backup assumes no orders are taken on the new cluster, but order taking resumes at 12:30, so a rollback would erase every order placed since then.
- type: contradiction
- impact: high
- evidence: D | "we restore the backup from step 1 to the old database and send traffic back to it."
- evidence: D | "12:30. Resume order taking."
- evidence: goal | "No order is lost, whether we stay on the new database or go back."
- check: A rehearsed rollback that places test orders on the new cluster, goes back, and confirms each one is on the old database.
- question: How will orders taken on the new cluster after 12:30 get back to the old database?

### AS-2
- finding: The claim that rollback is proven rests on unnamed reports of a restore time, with nothing to show that they are independent tests at today's data size or that they include deciding to go back and redirecting traffic.
- type: unsupported
- impact: high
- evidence: D | "three separate reports confirm we can restore in six minutes"
- evidence: goal | "If the move goes wrong, we are back on the old database within 15 minutes."
- check: The three reports, traced to their original test runs, and one timed end-to-end rollback from the decision to orders flowing on the old database.
- question: Has anyone timed the whole return to the old database, not only the restore, on a current full-size backup?

### AS-3
- finding: The schedule fills the entire 30-minute limit and assumes every step finishes on time and correctly, with no measured durations, no data check before resuming and no abort point if a step overruns.
- type: risk
- impact: high
- evidence: D | "12:00. Pause order taking and take a final backup of the old database."
- evidence: D | "12:10. Load the final changes into the new cluster."
- evidence: goal | "Order taking stops for no more than 30 minutes."
- check: A timed full rehearsal of steps 1 to 5 including a record-count and integrity check, with a stated latest time to abort.
- question: What happens if the load or a data check is not finished and passed by 12:30?

### AS-4
- finding: Removing `ship_code` assumes that the client version proves no reader uses the column and that the list of readers is complete, including reports and jobs that run only on weekdays.
- type: unsupported
- impact: high
- evidence: D | "All systems that read orders run client version 4 or later, so none of them needs `ship_code`."
- evidence: D | "12:20. Remove the unused `ship_code` column as part of the new table layout."
- evidence: goal | "Every system that reads orders today can still read them on Monday."
- check: An inventory of all readers and a search of their queries and database access logs for `ship_code`, covering at least a full week or a longer reporting cycle.
- question: Why remove the column during the move rather than later, after Monday's readers have run on the new cluster?

### AS-5
- finding: The go-back rule assumes that failure shows up as an error rate above 2% before 16:00, so lost or wrong data, or a reader that breaks on Monday, would not trigger it and has no planned way back.
- type: missing
- impact: medium
- evidence: D | "If error rates pass 2%, we restore the backup"
- evidence: D | "12:30 to 16:00. Watch error rates. The database engineer decides whether to go back."
- check: A written list of go-back triggers covering order counts, data mismatches and reader failures, with an owner and a procedure for after 16:00.
- question: Who can decide to go back, and how, if the problem first appears on Monday?

### AS-6
- finding: Pausing order taking is assumed to stop all changes to the orders database, but the plan says nothing about other writers such as status updates, cancellations or batch jobs.
- type: missing
- impact: medium
- evidence: D | "Pause order taking and take a final backup of the old database."
- evidence: D | "The old database stops receiving orders."
- check: A list of every process that writes to the orders database, or database logs showing no writes during a trial pause.
- question: What besides order taking writes to this database, and is all of it stopped before the final backup?
