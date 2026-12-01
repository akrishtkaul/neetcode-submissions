class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort(key = lambda x: x[0])


        output = []
        current_interval = intervals[0]

        for i in range(1, len(intervals)):
            new_interval = intervals[i]
            if current_interval[1] >= new_interval[0]:
                if current_interval[1] < new_interval[1]:
                    current_interval[1] = new_interval[1]

            if current_interval[1] < new_interval[0]:
                output.append(current_interval)
                current_interval = new_interval

        if current_interval:
            output.append(current_interval)

        return output

        