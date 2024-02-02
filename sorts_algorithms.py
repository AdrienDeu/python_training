# buble sort

def bubble_sort(x):
    for i in range(len(x) - 1, 0, -1):
        for j in range(i):
            if x[j] > x[j + 1]:
                x[j], x[j + 1] = x[j + 1], x[j] 
    return x


# buble sort opti 
def bubble_sort_opti(x):
    for i in range(len(x) - 1, 0, -1):
        tableau_trie = True
        for j in range(i):
            if x[j] > x[j + 1]:
                x[j], x[j + 1] = x[j + 1], x[j] 
                tableau_trie = False
    return x



# quick sort algorithms
def partition(x, low, high):
    pivot = x[high]
    
    i= low-1

    for j in range(low, high):
        if (x[j]<pivot):
            i=i+1
            temp = x[i]
            x[i] = x[j]
            x[j] = temp
    temp = x[i+1]
    x[i+1] = x[high]
    x[high] = temp
    return i+1
    

def quick_sort(x, low, high):
    if (low<high) :
        pivot = partition(x, low, high)
        quick_sort(x, low, pivot-1)
        quick_sort(x, pivot+1, high)
    return x






x = [5, 2, 3, 4, 1]
print(x)

sort = bubble_sort(x)
print(sort)

sort_opti = bubble_sort_opti(x)
print(sort_opti)

sorted_quick = quick_sort(x, 0, len(x)-1)
print(sorted_quick)