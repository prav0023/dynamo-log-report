#!/bin/bash

mkdir -p /logs/verifier
pytest /tests/test_outputs.py --ctrf /logs/verifier/ctrf.json -q

# Output the final reward score to the correct path
if [ $? -eq 0 ]; then
  echo -n "1" > /logs/verifier/reward.txt
else
  echo -n "0" > /logs/verifier/reward.txt
fi