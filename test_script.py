import os
import sys

print("Testing React Project")


# Test 1

if not os.path.exists("src"):
    print("src folder missing")
    sys.exit(1)


# Test 2

result = os.system("npm run build")

if result != 0:
    print("Build Failed")
    sys.exit(1)


print("Test Passed")

sys.exit(0)

