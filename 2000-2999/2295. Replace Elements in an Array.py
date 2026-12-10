class Solution:

  def arrayChange(
      self, nums: list[int], operations: list[list[int]]
  ) -> list[int]:
    # Map each current value in nums to its index
    pos = {val: idx for idx, val in enumerate(nums)}

    for old_val, new_val in operations:
      idx = pos.pop(old_val)  # Retrieve index and remove stale old_val key
      nums[idx] = new_val  # Update array in place
      pos[new_val] = idx  # Register new_val at the same index

    return nums