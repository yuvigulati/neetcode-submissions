class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        # Step 2: BUCKET - buckets[f] holds the numbers that appear exactly f times
        # Size n + 1 because a frequency can be anywhere from 1 to n
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)


        # Step 3: SELECT - walk from the highest frequency down, collect k numbers
        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result





        
    
                    

        



