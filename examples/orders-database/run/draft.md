# Orders database move: plan

Owner: Platform team. Version 3, 11 November.

## Summary

We are ready to move on Saturday 14 November. Saturday is our quiet day, and rollback is proven: three separate reports confirm we can restore in six minutes, well inside the 15-minute limit.

## Steps

1. 12:00. Pause order taking and take a final backup of the old database.
2. 12:10. Load the final changes into the new cluster.
3. 12:20. Remove the unused `ship_code` column as part of the new table layout.
4. 12:25. Send all reads and writes to the new cluster. The old database stops receiving orders.
5. 12:30. Resume order taking.
6. 12:30 to 16:00. Watch error rates. The database engineer decides whether to go back.

## Going back

If error rates pass 2%, we restore the backup from step 1 to the old database and send traffic back to it.

## Compatibility

All systems that read orders run client version 4 or later, so none of them needs `ship_code`.

## People

A database engineer and an application engineer are on call for the whole window.
