import numpy as np
import pytest

from iranges import IRanges, lib_iranges

__author__ = "btraven"
__copyright__ = "jkanche"
__license__ = "MIT"

ir = IRanges([2, 10], [1, 3])
starts, ends = np.array([2, 10], dtype=np.int32), np.array([3, 13], dtype=np.int32)
groups = [np.array([0, 1], dtype=np.int32)]

CALLS = {
    "find_overlaps": lambda: ir.find_overlaps(ir, num_threads=0),
    "precede": lambda: ir.precede(ir, num_threads=0),
    "follow": lambda: ir.follow(ir, num_threads=0),
    "nearest": lambda: ir.nearest(ir, num_threads=0),
    "find_overlaps_groups": lambda: lib_iranges.find_overlaps_groups(
        starts, ends, groups, starts, ends, groups, num_threads=0
    ),
    "nearest_groups": lambda: lib_iranges.nearest_groups(starts, ends, groups, starts, ends, groups, num_threads=0),
}


@pytest.mark.parametrize("name", CALLS)
def test_num_threads_zero_raises(name):
    with pytest.raises(ValueError, match="num_threads must be >= 1"):
        CALLS[name]()
