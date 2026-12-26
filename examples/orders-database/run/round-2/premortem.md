### PM-R1
- on: PM-1
- move: support
- reason: Keeping `ship_code` would not be enough, because the warehouse feed connects straight to the database and step 4 moves reads to the new cluster, with nothing showing the partner will be repointed. The partner also asked to be told before any change, and the plan has no step for that.
- evidence: D | "12:25. Send all reads and writes to the new cluster."
- evidence: S6 | "Until then, please let us know before you change anything on your side."

### PM-R2
- on: SC-1
- move: challenge
- reason: The untested-restore point holds, but 58 minutes is not a reliable figure (this also affects PM-2 and DA-1), because 1.4 TB is the size on disk and no source gives the size of the backup. The old database also stops receiving orders, so sending traffic back to it may need no restore at all, though orders taken on the new cluster would still have to be copied over.
- evidence: S4 | "| Orders database, size on disk | 1.4 TB |"
- evidence: D | "The old database stops receiving orders."

### PM-R3
- on: PM-6
- move: challenge
- reason: The 2.3 GB per second requirement assumes all 1.4 TB is moved during the pause, but step 2 loads only the final changes and the plan does not say the final backup is a full one (the same applies to the plain-copy estimate in DA-6). What still holds is that no backup, load or switch time has been measured.
- evidence: D | "12:10. Load the final changes into the new cluster."
