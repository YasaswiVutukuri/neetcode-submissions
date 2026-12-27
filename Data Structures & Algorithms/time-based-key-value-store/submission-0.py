
class TimeMap:

    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:

        if key not in self.data:
            self.data[key] = []

        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.data:
            return ""

        l = 0
        r = len(self.data[key]) - 1

        while l <= r:
            mid = (l + r) // 2

            if self.data[key][mid][0] <= timestamp:
                l = mid + 1
            else:
                r = mid - 1

        if r < 0:
            return ""

        return self.data[key][r][1]
