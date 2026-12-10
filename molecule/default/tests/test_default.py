import os
import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]
).get_hosts("all")


def test_swap_available(host):
    swaps = host.file("/proc/swaps").content_string.strip().splitlines()
    assert host.file("/swapfile").exists or len(swaps) > 1


def test_sysctl_values(host):
    assert host.sysctl("vm.swappiness") == 10
    assert host.sysctl("vm.vfs_cache_pressure") == 50
