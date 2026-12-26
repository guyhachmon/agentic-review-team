### SC-R1
- on: SC-3
- move: support
- reason: Keeping `ship_code` would not be enough: nothing shows the warehouse's unlisted direct connection will be repointed, so it could keep reading the old database and receive no new orders. The partner also asked to be told before any change, which covers the switch itself.
- evidence: D | "12:25. Send all reads and writes to the new cluster. The old database stops receiving orders."
- evidence: S6 | "Until then, please let us know before you change anything on your side."

### SC-R2
- on: PM-6
- move: challenge
- reason: The 2.3 GB per second figure assumes all 1.4 TB is backed up and moved inside the pause, but the plan loads only "final changes", which suggests the bulk is loaded beforehand, and the final backup's type is not stated. The overrun is untested rather than shown, and the same limit applies to DA-6's 58-minute plain copy.
- evidence: D | "12:10. Load the final changes into the new cluster."

### SC-R3
- on: PM-2
- move: challenge
- reason: "About 58 minutes" treats size on disk as the number of bytes a restore must read, and no source gives the backup's size or format. It is an estimate that fails if the backup is much smaller (under about 360 GB could be read in 15 minutes), so the firm point is that no full restore has been timed; this also applies to SC-1 and DA-1.
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: S1 | "Next: repeat with a full copy once we have the disk space."

### SC-R4
- on: PM-5
- move: challenge
- reason: The table covers only two four-hour windows per day, so it cannot show this is the busiest slot of the week. It shows only that Saturday is the highest day in both windows measured.
- evidence: S7 | "| Day | 03:00 to 07:00 | 12:00 to 16:00 |"
