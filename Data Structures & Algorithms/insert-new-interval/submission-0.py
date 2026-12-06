class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        ## greedy approach allows me to do this in one pass
        ## need to check at each point if i need to merge, or if new interval is strictly dominated either way
        # case 1: end of new interval is before the start of the current interval
        # > append new interval to the growing output list then append the rest of the intervals from current onwards to 
        # the output and return
        """ """
        # case 2: start of new interval is after the end of the current interval
        # append current interval to the result list and continue
        # case 3: anything in between means that there is a merge so i need to change the new interval to cover the merge
        # - make start of new interval the min of current interval start and new interval start
        # - make end of new interval the max of current interval end and new interval end


        # data structures needed:
        # - an array for output list

        output = []

        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]:
                output.append(newInterval)
                return output + intervals[i:]
            elif newInterval[0] > intervals[i][1]:
                output.append(intervals[i])
            else:
                newInterval =[
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1])
                ]
        output.append(newInterval)
        return output
        