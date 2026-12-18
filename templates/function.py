# CPT JSON
import json
import sys


# Submission
def solution(matrix, target):
    return any(target in row for row in matrix)


# Local runner
def debug(*args):
    print(*args, file=sys.stderr)


for i, line in enumerate(sys.stdin, 1):
    print(f"Case {i}: {json.dumps(solution(*json.loads(line)))}")
