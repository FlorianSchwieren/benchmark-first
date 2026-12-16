#!/bin/bash
# verify.py writes the reward. If it crashes, no reward exists and Harbor
# records the trial as an error instead of scoring the agent.
exec python3 /tests/verify.py /tests/baseline.db /app/shop.db /logs/verifier
