'''
day 21 - q1. leetcode 20. valid parentheses and q2. leetcode 71. Simplify Path
'''

def push(stack, value):
    stack = stack + [value]
    return stack

def pop_stack(stack):
    if len(stack) == 0:
        return None
    else:
        stack = stack[:-1]
        return stack

'''def main():
    stack = []
    string = "{}[](]"
    valid = True

    for i in string:
        if i =="(" or i == "[" or i == "{":
            stack = push(stack, i)
        else:
            if len(stack) == 0:
                valid = False
                break
            if i == ")" and stack[-1] == "(":
                stack = pop_stack(stack)
            elif i == "]" and stack[-1] == "[":
                stack = pop_stack(stack)
            elif i == "}" and stack[-1] == "{":
                stack = pop_stack(stack)
            else:
                valid = False

    if len(stack) == 0 and valid:
        print("True")
    else:
        print("False")
'''

def main():

    path = "/.../a/../b/c/../d/./"
    path = "/../"
    #path = "/home/user/Documents/../Pictures"
    #path = "/home/"
    #path = "/home//foo/"
    ans = path.split("/")
    #print(ans)

    stack = []

    for i in ans:
        if i == ".":
            continue
        elif i == "..":
            if len(stack) > 1:
                stack = pop_stack(stack)
                stack = pop_stack(stack)
        elif i == "":
            continue
        else:
            stack = push(stack, "/")
            stack = push(stack, i)

    string = ""
    if len(stack) == 0:
        string = "/"

    for i in stack:
        string += i

    print(string)

main()
