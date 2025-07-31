#!/bin/bash
# This script is used to run an isolated experiment for model `v15_iter_8`.
# It executes `run_experiments.sh` for this specific model and redirects
# both stdout and stderr to a log file named `debug_run.log` for focused analysis.

./run_experiments.sh "v15_iter_8" > debug_run.log 2>&1
