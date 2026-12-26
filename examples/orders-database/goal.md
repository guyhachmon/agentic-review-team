# Decision

Should we move the orders database to the new cluster on Saturday 14 November, 12:00 to 16:00?

## Requirements

1. Order taking stops for no more than 30 minutes.
2. If the move goes wrong, we are back on the old database within 15 minutes.
3. No order is lost, whether we stay on the new database or go back.
4. Every system that reads orders today can still read them on Monday.
