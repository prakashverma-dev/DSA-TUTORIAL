
def patterndown(n):


    for i in range(0, n):
        for j in range(n, i, -1):
            print("*", end=" ")
        print()

    for i in range(0, n):
        for j in range(0, i+1):
            print("*", end=" ")
        print()



patterndown(5)   