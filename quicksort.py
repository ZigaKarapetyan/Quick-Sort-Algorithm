#TT361 lab 2

def quick_sorted(arr):
    if len(arr)<=1:
        return arr
    
    Lelem=arr[-1]

    right = [j for j in arr[:-1] if j>Lelem]
    left = [j for j in arr[:-1] if j<=Lelem]

    return quick_sorted(left) + [Lelem] + quick_sorted(right)

arr=[45, 2, 11, 10, 3, 5, 77, 51]
print(arr)
print("sorted: ", quick_sorted(arr))