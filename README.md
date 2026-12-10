# Queue policy example

A small Python example for verifying repository documentation and source citations.
The retry policy lives in `queue_policy.py`. Call `retry_delay_seconds` with
the number of the attempt that failed. A return value of `None` ends the job.

Run `python3 -m unittest -v` to check the examples. No dependencies are required.
