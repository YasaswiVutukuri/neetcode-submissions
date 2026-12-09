class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1. Build a frequency dictionary
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
            
        # 2. Sort dictionary items by frequency in descending order
        # item[1] is the frequency value; reverse=True sorts highest to lowest
        sorted_items = sorted(freq.items(), key=lambda item: item[1], reverse=True)
        
        # 3. Initialize count = 0 and result list
        count = 0
        result = []
        
        # 4. Traverse the sorted items
        for num, _ in sorted_items:
            # 5. Append the element to the result
            result.append(num)
            # 6. Increase count
            count += 1
            # 7. Stop when count == k
            if count == k:
                break
                
        return result