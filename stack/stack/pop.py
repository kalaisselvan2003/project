stack = [20, 30, 50, 50, 40, 50, 80, 50, 80, 60]
if len(stack) == 0:
    print("stack underflow")
else:
    removed = stack.pop()
    print("popped element:", removed)
print("stack aften pop:", stack)