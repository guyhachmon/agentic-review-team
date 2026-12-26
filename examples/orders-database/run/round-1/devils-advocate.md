### DA-1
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

### DA-2
- finding: A warehouse system that is missing from the inventory reads the database directly on client version 3, which reads ship_code, and its owner does not plan to upgrade until late January, so nothing shows it will still work on Monday and, if its feed stops, nothing ships.
- type: contradiction
- impact: high
- evidence: S5 | "All systems are on version 4 or later. Version 3 clients read the `ship_code` column."
- evidence: S5 | "Last updated 2 August."
- evidence: S6 | "We connected to your orders database directly in September. We're on client version 3 and plan to upgrade in the second half of January, after the holiday peak."
- evidence: S6 | "The feed drives our picking lines, so if it stops, nothing ships."
- check: A connection log of every current client and version, plus a test of the warehouse feed against the new cluster.
- question: Has the warehouse partner been told of the date, and has its feed been proven against the new cluster?

### DA-3
- finding: The only database engineer leaves at 14:00, two hours before the window ends, and the next one starts on Sunday at 08:00, leaving 18 hours without database cover after a change that may need rolling back.
- type: risk
- impact: high
- evidence: S2 | "One database engineer is available on Saturday 14 November, 08:00 to 14:00. After 14:00 the next database engineer on the rota starts on Sunday at 08:00."
- check: A revised rota naming a database engineer through the window and the rest of the weekend.
- question: Who can carry out a rollback at 15:00 on Saturday or overnight?

### DA-4
- finding: The window is the busiest of those listed, at 1,150 orders per hour against 60 early on Saturday and 35 early on Tuesday, so a 30-minute stop would turn away about 575 orders and every later problem would affect far more orders.
- type: risk
- impact: high
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- evidence: S7 | "| Tuesday | 35 | 580 |"
- check: A comparison of candidate windows using order volume and database engineer availability, such as a weekday 03:00 to 07:00.
- question: Why move at the Saturday peak when a window with about one thirtieth of the traffic exists?

### DA-5
- finding: No source shows how orders taken on the new database would be carried back to the old one, so returning to it could lose them, about 1,150 for each hour of Saturday afternoon trading.
- type: missing
- impact: high
- evidence: S2 | "Rollback is in good shape. Tuesday's restore test came in at six minutes."
- evidence: S1 | "Next: repeat with a full copy once we have the disk space."
- evidence: S7 | "| Saturday | 60 | 1,150 |"
- check: A rollback rehearsal that writes orders to the new database, goes back, and reconciles every order.
- question: How do orders accepted after the switch get back to the old database?

### DA-6
- finding: No source gives the move method or a measured duration, so the 30-minute limit on stopping order taking is untested, and a plain copy at 400 MB per second (if that rate applied) would already take about 58 minutes.
- type: unsupported
- impact: medium
- evidence: S1 | "Next: repeat with a full copy once we have the disk space."
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S4 | "| Backup storage, sustained read speed | 400 MB per second |"
- check: A full-size rehearsal of the actual move, timing the interval in which orders cannot be taken.
- question: How will the data get to the new cluster, and how long were orders stopped when that was rehearsed?
