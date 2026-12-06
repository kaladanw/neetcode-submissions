class MinStack:
    # can use built in python functions for push (insert at 0th index), pop, top (return 0th element)
    # for get min i can loop through the list and find the minimum - but this is O(n)
    # tried to do it by maintaining index of the current minimum at each element of the array
    def __init__(self):
        self.stack = []
        self.min_stack = []
        self.min_idx = 0
        

    def push(self, val: int) -> None:
        self.stack.insert(0, val)
        ## if val is the new min then the minimum value index is 0
        if not self.min_stack:
            self.min_stack.insert(0,0)
        elif val < self.stack[self.min_idx + 1]:
            self.min_stack.insert(0,0)
            self.min_idx = 0
        else:
            self.min_idx += 1
            self.min_stack.insert(0, self.min_idx)

    def pop(self) -> None:
        self.stack.pop(0)
        self.min_stack.pop(0)

        if self.min_stack:
            self.min_idx = self.min_stack[0]
        else:
            self.min_idx = 0

    def top(self) -> int:
        return self.stack[0]
        

    def getMin(self) -> int:
        return self.stack[self.min_idx]
        
