class MinStack:

    # initializes stack object
    def __init__(self):
        self.stack = []
        self.min_stack = []
        

    # pushes val into stack
    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.min_stack:
            val = min(val, self.min_stack[-1])
        self.min_stack.append(val) 

        

    # removes the element on the top of the stack
    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()
        

    # gets the top element of the stack
    def top(self) -> int:
        return self.stack[-1]

    # retrieves the minimum element in the stack
    def getMin(self) -> int:
        return self.min_stack[-1]