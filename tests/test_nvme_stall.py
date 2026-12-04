import shutil
import subprocess
import unittest
from pathlib import Path


@unittest.skipUnless(shutil.which('bash'), 'Bash is required')
class NvmeStallTests(unittest.TestCase):
    def test_unchanged_progress_aborts_once_after_threshold(self):
        source = (Path(__file__).parents[1] / 'SmartWatch/ugreen-smart-report.sh').read_text(encoding='utf-8')
        tested = source.split('\nattempt_abort_stalled_nvme_tests() {', 1)[1].split('\n########################################', 1)[0]
        fixture = r'''
set -e
NVME_STALL_DETECTION=true
STARTED_NVME_DRIVES=(/dev/nvme-test)
NVME_STALL_ABORT_ATTEMPTED_DRIVES=()
ABORT_FAILED_NVME_DRIVES=()
ABORTED_NVME_DRIVES=()
declare -A NVME_LAST_COMPLETION=() NVME_SAME_COMPLETION_POLLS=()
progress=19
calls=0
is_true() { test "$1" = true; }
array_contains() {
  local target=$1
  shift
  local item
  for item in "$@"; do
    if [ "$item" = "$target" ]; then return 0; fi
  done
  return 1
}
get_nvme_stall_min_elapsed() { echo 3; }
get_nvme_stall_polls() { echo 3; }
is_nvme_test_running() { test "$calls" -eq 0; }
get_nvme_current_completion() { printf '%s\n' "$progress"; }
get_cached_device_label() { printf '%s' "$1"; }
tr_text() { printf '%s' "$2"; }
log() { :; }
sleep() { :; }
abort_nvme_test() { calls=$((calls+1)); }
'''
        assertions = r'''
attempt_abort_stalled_nvme_tests short 2
test "${#NVME_LAST_COMPLETION[@]}" -eq 0
attempt_abort_stalled_nvme_tests short 3
progress=20
attempt_abort_stalled_nvme_tests short 4
attempt_abort_stalled_nvme_tests short 5
test "$calls" -eq 0
attempt_abort_stalled_nvme_tests short 6
attempt_abort_stalled_nvme_tests short 7
test "$calls" -eq 1
test "${ABORTED_NVME_DRIVES[0]}" = /dev/nvme-test
'''
        subprocess.run(
            ['bash'], input=fixture + '\nattempt_abort_stalled_nvme_tests() {' + tested + assertions,
            text=True, check=True, timeout=15,
        )


if __name__ == '__main__':
    unittest.main()
