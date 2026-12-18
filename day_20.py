'''
day 20 - stack menu

top = -1
n = 5
[12, 100, 500, 50, 5000]
push - increment top and then push
pop - pop and then decrement
'''
def menu():
    print("1. Push")
    print("2. Pop")
    print("0. Exit")
    ans = input("Enter a number: ")
    return ans

def main():
    stack = []

    while True:
        ans = menu()
        if ans == "0":
            print("exit")
            break
        elif ans == '1':
            value = input("Enter a value to push: ")
            stack.append(value)
            print("Stack Push:", stack)
        elif ans == '2':
            if len(stack) == 0:
                print("Stack empty")
            else:
                stack.pop()
                print("Stack Pop:", stack)

main()
