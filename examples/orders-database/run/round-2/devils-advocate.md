### DA-R1
- on: DA-1
- move: challenge
- reason: My rollback-time conclusion assumed a restore is needed, but the old database takes no orders after the switch and no step changes or removes it, so sending traffic back without restoring may be far quicker than 58 minutes. That holds only if the old database is kept intact, and orders taken on the new cluster would still have to be copied back.
- evidence: D | "The old database stops receiving orders."

### DA-R2
- on: DA-6
- move: challenge
- reason: The plan loads only the "final changes" at 12:10, which implies the bulk is copied beforehand, so the 58-minute full-copy estimate does not measure the pause. The pause is still untimed, including the final backup.
- evidence: D | "12:10. Load the final changes into the new cluster."

### DA-R3
- on: DA-2
- move: support
- reason: The partner asks for notice before any change and the plan includes none. Keeping `ship_code` would not be enough, because a direct connection left pointing at the old database would stop seeing new orders unless it is also moved to the new cluster.
- evidence: S6 | "Until then, please let us know before you change anything on your side."

### DA-R4
- on: PM-5
- move: challenge
- reason: The table gives only two four-hour windows per day, so it does not show that this is the busiest slot of the week. It does show that it is the busiest of those listed and that Saturday is not quiet in either window.
- evidence: S7 | "| Day | 03:00 to 07:00 | 12:00 to 16:00 |"

### DA-R5
- on: SC-1
- move: challenge
- reason: The 58-minute estimate takes size on disk as the amount read from backup, but no document gives the backup's size, and compression or left-out indexes could make it much smaller. The six-minute test still says nothing about full-data restore time.
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
