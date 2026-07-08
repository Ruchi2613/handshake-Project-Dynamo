#!/bin/bash

mkdir -p /logs/verifier

# Run pytest and write ctrf.json
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py
pytest_exit_code=$?

# Write reward.txt based on exit code
if [ $pytest_exit_code -eq 0 ]; then
  echo "1" > /logs/verifier/reward.txt
else
  echo "0" > /logs/verifier/reward.txt
fi

exit $pytest_exit_code

