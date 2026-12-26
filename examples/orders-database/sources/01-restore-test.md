# Restore test, 3 November

We restored the orders database from backup on the test cluster to check the procedure.

- Contents: table structure and reference tables only. Customer and order rows were left out to save time.
- Duration: 6 minutes from start to accepting connections.
- Result: the procedure works. No errors.

Next: repeat with a full copy once we have the disk space.
