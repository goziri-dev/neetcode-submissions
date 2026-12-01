class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # map of seen numbers -> occurrence count
        counts = {}

        # loop through the array once
        for num in nums:
            if num not in counts:
                # not seen: add key with default value 0
                counts[num] = 0
            else:
                # already seen: increase occurrence by 1
                counts[num] += 1

        # array of map keys sorted by occurrence ascending
        sorted_by_occurrence = sorted(counts.keys(), key=lambda key: counts[key])

        # return the last k items
        return sorted_by_occurrence[-k:]
