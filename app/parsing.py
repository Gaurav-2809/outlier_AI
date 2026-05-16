import dataclasses, json, sys
from enum import Enum
from pathlib import Path
from typing import List


class TestStatus(Enum):
 PASSED = 1
 FAILED = 2
 SKIPPED = 3
 ERROR = 4


@dataclasses.dataclass
class TestResult:
 name: str
 status: TestStatus


### DO NOT MODIFY THE CODE ABOVE ###
### Implement the parsing logic below ###
def parse_test_output(stdout_content: str, stderr_content: str) -> List[TestResult]:
    results = []

    for line in stdout_content.splitlines():
        line = line.strip()

        if " PASSED" in line:
            name = line.split(" PASSED")[0].strip()
            results.append(TestResult(name=name, status=TestStatus.PASSED))

        elif " FAILED" in line:
            name = line.split(" FAILED")[0].strip()
            results.append(TestResult(name=name, status=TestStatus.FAILED))

        elif " SKIPPED" in line:
            name = line.split(" SKIPPED")[0].strip()
            results.append(TestResult(name=name, status=TestStatus.SKIPPED))

        elif " ERROR" in line:
            name = line.split(" ERROR")[0].strip()
            results.append(TestResult(name=name, status=TestStatus.ERROR))

    return results
### Implement the parsing logic above ###
### DO NOT MODIFY THE CODE BELOW ###
def export_to_json(results, output_path):
 json_results = {'tests': [{'name': r.name, 'status': r.status.name} for r in results]}
 with open(output_path, 'w') as f:
  json.dump(json_results, f, indent=2)


def main(stdout_path, stderr_path, output_path):
 with open(stdout_path) as f: stdout = f.read()
 with open(stderr_path) as f: stderr = f.read()
 results = parse_test_output(stdout, stderr)
 export_to_json(results, output_path)


if __name__ == '__main__':
 if len(sys.argv) != 4:
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))