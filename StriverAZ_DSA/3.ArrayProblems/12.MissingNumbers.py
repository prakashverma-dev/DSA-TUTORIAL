'''  
# Finding Missing Number in an Array -

arr[] = [1, 2, 4, 5] ; N = 5

Given array original size i.e N = 5 and given N-1 numbers.There is one missing number we need to find that one.
Here it is 3.


Approach : Brute Force ---> Better ----> Optimal






'''

# 1.Brute Force - using linear search, first we store the value from 1 to original size of array N and then look into the array while picking each num from series to it to check if present make counter true else false. If at the end counter still false means that serioes number is missing.

# It takes - O(n^2) Time and O(1) Space

def missingNum(arr, N):
    n = len(arr) 

    for num in range(1, N+1):

        # print(i) 
        for i in range(n):

            exist = False

            if num == arr[i]:
                exist = True
                break
            
        if exist == False :
            return num


N = 8 # Array Original Size 
print(missingNum([8, 2, 4, 5, 3, 7, 1], N))


# Good Approch :  Using Hashing Array/Frequency array - O(n) Time and O(n) Space 

