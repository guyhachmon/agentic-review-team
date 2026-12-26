### F1
- merges: SC-2, AS-1, PM-3, DA-5
- headline: Going back as written, by restoring the 12:00 backup, would lose the orders taken on the new cluster after 12:30.
- verdict: stands
- impact: high
- why: Order taking resumes on the new cluster at 12:30, the backup was taken at 12:00, and no step carries later orders back, which breaks requirement 3. At the Saturday average of 1,150 an hour, a return at 16:00 would put about 4,000 orders at risk.
- check: Rehearse a return that places test orders on the new cluster, goes back, and finds every one on the old database.
- question: How will orders taken after 12:30 get back to the old database?

### F2
- merges: SC-3, PM-1, DA-2, AS-4
- headline: The warehouse partner reads the database directly with a client version that needs `ship_code`, which the plan removes.
- verdict: stands
- impact: high
- why: The partner connected in September on version 3, after the 2 August inventory the plan relies on, and says nothing ships if its feed stops. Keeping the column would not be enough: the plan shows no step to repoint this connection or give the notice the partner asked for, and whether other unlisted readers exist is unknown.
- check: List every client in the connection logs, including weekday-only jobs, and test the warehouse feed against the new cluster.
- question: Will you keep `ship_code` and move the warehouse connection with its agreement, or wait until it has upgraded?

### F3
- merges: SC-1, PM-2, DA-1, AS-2
- headline: Nothing shows you can be back on the old database within 15 minutes.
- verdict: stands
- impact: high
- why: The "three reports" are one test (the weekly note repeats it and the steering update cites the weekly note), and it left out all customer and order rows. The real time is unknown: about 58 minutes assumes 1.4 TB on disk must all be read at 400 MB per second, the backup's size is not given, and returning to an untouched old database might need no restore.
- check: Time the whole return, from the decision to orders flowing on the old database, at full data size and by the method you intend to use.
- question: Will you approve the move before a full-size return has been timed at 15 minutes or less?

### F4
- merges: SC-5, PM-4, DA-3
- headline: The database engineer, who decides whether to go back, is only available until 14:00.
- verdict: stands
- impact: high
- why: The plan says a database engineer is on call for the whole 12:00 to 16:00 window, but the rota note says the one available leaves at 14:00 and the next starts Sunday at 08:00. No later rota change appears in the documents.
- check: A confirmed rota naming a database engineer through 16:00 and for the hours after it.
- question: Who can decide and carry out a return after 14:00?

### F5
- merges: SC-6, AS-3, PM-6, DA-6
- headline: Nothing shows the pause will stay within 30 minutes.
- verdict: stands
- impact: high
- why: The steps fill all 30 minutes, with no measured backup, load or switch time, no data check before resuming and no point at which to abort. An actual overrun is not shown: estimates of 2.3 GB per second or 58 minutes assume all the data moves during the pause, while step 2 loads only the final changes.
- check: A timed full-size rehearsal of steps 1 to 5, including the final backup and a record-count check.
- question: What happens if the load or the data check has not passed by 12:30?

### F6
- merges: SC-4, PM-5, DA-4
- headline: Saturday is not a quiet day, and 12:00 to 16:00 on Saturday is the busiest period in the order table.
- verdict: stands
- impact: high
- why: Saturday averages 1,150 orders an hour in this window, more than any other figure in the table, and is also the highest day from 03:00 to 07:00. The table covers only those two windows, so it does not show the busiest time of the whole week.
- check: Compare candidate windows using hourly order counts and database engineer availability.
- question: Why not move in an early weekday window, about 35 to 44 orders an hour, if an engineer can be rostered then?

### F7
- merges: AS-5
- headline: The only stated reason to go back is an error rate above 2%.
- verdict: stands
- impact: medium
- why: Lost or wrong data, or a system that cannot read on Monday, need not raise that rate. Monitoring is listed only until 16:00, and the plan does not say who acts on a problem found later.
- check: A written list of reasons to go back, including order count mismatches and reader failures, with an owner for after 16:00.
- question: Who can decide to go back if the problem first appears on Monday?

### F8
- merges: AS-6
- headline: The plan does not say whether anything besides order taking writes to the database during the pause.
- verdict: open
- impact: medium
- why: Step 1 pauses only order taking, but no document shows whether status updates, cancellations or batch jobs exist and would keep writing. If they do, changes could be missed by the final backup or load.
- check: List every process that writes to the database, or check its logs during a trial pause.
- question: What else writes to this database, and will all of it be stopped before the final backup?
