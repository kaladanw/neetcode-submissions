class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # need to find if a car will catch up to any particular car
        # when it catches up then they become part of a fleet
        # don't need to worry about cars overtaking
        # if a car starts behind another car and is also moving more slowly, then they will never be in the same fleet
        # three cases: start behind and catch up before target; start behind and catch up at target; never catch up
        # sort by position in reverse order and traverse that new sorted list
        # compute the time a car will reach the target and append it to a stack
        # check if each new element will reach target before, after, or at the same time as the previously added element
        # if it is before or the same time, then they are a part of the same fleet(guaranteed because of the sort)
        # - in this case we pop the element we just added as it would be redundant to include it
        # - if not then it can remain in the stack
        # return the len(stack) after looping through the sorted list

        pos_order = [(p,s) for p,s in zip(position, speed)]
        pos_order.sort(reverse=True) # sorted by position in desc order
        stack = [] # each element in stack represents a fleet

        for p,s in pos_order:
            time = (target - p) / s
            stack.append(time)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)


        