

def bubbleSort(arr):

    n = len(arr)
    comp = 0
    swap  = 0
    for i in range(n-1, 0, - 1): # run from n-1 till 1 index. 
        
        for k in range(0, (n-2)+1): # run from 0 to till n-2 index.
             
             if arr[k] > arr[k+1]:
                #  swap -
                # print("No of swaps:", k)
                # print("no of comparison", comp)
                
                comp = comp + 1
                arr[k], arr[k+1] = arr[k+1], arr[k]
                swap = swap + 1

    print(arr)
    print(comp)
    print(swap)

arr = [12, 7, 5, 19, 8, 3]
bubbleSort(arr) 

# Time Complexity : O(N^2)
# Space Complexity : O(1)  




