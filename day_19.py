'''
day 19 - leetcode Q.51

51. N-Queens
The n-queens puzzle is the problem of placing n queens on an n x n chessboard such that no two queens attack each other.
Given an integer n, return all distinct solutions to the n-queens puzzle. You may return the answer in any order.
Each solution contains a distinct board configuration of the n-queens' placement, where 'Q' and '.' both indicate a queen and an empty space, respectively.

Constraints:
- 1 <= n <= 9
'''

def check(i, j, ans):
    for k in range(len(ans)):
        if i == ans[k][0] or j == ans[k][1]:
            return False
        elif i-j == ans[k][0] - ans[k][1]:
            return False
        elif i+j == ans[k][0] + ans[k][1]:
            return False
    return True

def main():
    ans = []
    n = 4
    i = 0
    j =0
    count = 0
    while i <= n:
        found = False
        while j < n:
            if check(i,j, ans):
                ans.append([i,j])
                found = True
                i+= 1
                j = 0
                break
            j += 1

        if i == n:
            #print(ans)
            final_ans = []
            for k in range(n):
                string = ""
                for l in range(n):
                    if [k,l] in ans:
                        string = string + "Q "
                    else:
                        string = string + ". "
                final_ans.append(string)
            count += 1

            print(final_ans)
            '''for m in final_ans:
                print(m)'''
            found = False

        if not found:
            if i <= 0:
                break
            i -= 1
            j= ans[i][1] + 1
            ans.pop()
    print(count)

main()
