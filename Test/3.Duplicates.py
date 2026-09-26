

def countFrequencies(arr):

    n = len(arr)

    max_val = max(arr)
    hasharr = [0] * (max_val + 1)

    for i in range(n):
         hasharr[arr[i]] +=  1


    # Prepare result
    result = []
    for i in range(len(hasharr)):
         if hasharr[i] != 0:
              result.append([i, hasharr[i]]) 
         
    print(result)

    temp = []
    for i in range(2, len(result)):
         temp.append(result[i])
     
    print(temp)
         

def take(arr):

     # j = 2, 3, 4, 6, 7, 7
     for i in range(len(arr)):

          print(arr[i])
          # if arr[i][2] : arr[]
          # for j in range(i+1, len(arr[i])):

               # print(arr[j])




countFrequencies([7, 15, 22, 7, 15, 9, 22, 7, 3, 5, 9, 12, 22, 7])
# take([[3, 1], [5, 1], [7, 4], [9, 2], [12, 1], [15, 2], [22, 3]]) 