from collections import defaultdict

class Solution:
    def groupThePeople(self, groupSizes: list[int]) -> list[list[int]]:
        groups = defaultdict(list)
        res = []
        for person_id, size in enumerate(groupSizes):
            groups[size].append(person_id)
            if len(groups[size]) == size:
                res.append(groups[size])
                groups[size] = []
        return res