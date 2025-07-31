#!/bin/bash
# test_cli_runner.sh

echo "--- Testing run_experiments.sh CLI argument handling ---"
errors=0

# Test 1: Success case (with model name argument)
echo "Running test 1: Should succeed with 'v3_configurable' argument."
if ./run_experiments.sh v3_configurable > /dev/null 2>&1; then
    echo "✅ Test 1 PASSED: Script exited with 0 as expected."
else
    echo "❌ Test 1 FAILED: Script exited with a non-zero status."
    errors=$((errors + 1))
fi

echo ""

# Test 2: Failure case (without argument)
echo "Running test 2: Should fail without any arguments."
# The command is expected to fail, so we check its exit code manually.
./run_experiments.sh > /dev/null 2>&1
exit_code=$?
if [ $exit_code -eq 1 ]; then
    echo "✅ Test 2 PASSED: Script exited with status 1 as expected."
else
    echo "❌ Test 2 FAILED: Script exited with status $exit_code, but expected 1."
    errors=$((errors + 1))
fi

echo ""

if [ $errors -eq 0 ]; then
    echo "--- ✅ All tests passed! ---"
    exit 0
else
    echo "--- ❌ Some tests failed. ---"
    exit 1
fi
