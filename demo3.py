import time, random

# -------- Sorting Algorithms --------
def insertion_sort(a):
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]; j -= 1
        a[j+1] = key

def merge_sort(a):
    if len(a) <= 1: return a
    mid = len(a)//2
    return merge(merge_sort(a[:mid]), merge_sort(a[mid:]))

def merge(l, r):
    res = []; i = j = 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]: res.append(l[i]); i += 1
        else: res.append(r[j]); j += 1
    return res + l[i:] + r[j:]

def quick_sort(a, low, high):
    if low < high:
        pi = partition(a, low, high)
        quick_sort(a, low, pi-1)
        quick_sort(a, pi+1, high)

def partition(a, low, high):
    pivot, i = a[high], low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1; a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    return i + 1

# -------- Utility Functions --------
def measure(f, arr, quick=False):
    a = arr.copy(); start = time.time()
    if quick: f(a, 0, len(a)-1)
    else:
        res = f(a)
        if res is not None: a = res
    return (time.time() - start) * 1000

def generate(n):
    random.seed(42)
    return ([random.randint(1,100000) for _ in range(n)],
            list(range(n)),
            list(range(n,0,-1)))

# -------- Main --------
if __name__ == "__main__":
    print("Correctness Check:")
    test = [5,2,9,1,5,6]
    t1 = test.copy(); insertion_sort(t1)
    t2 = merge_sort(test.copy())
    t3 = test.copy(); quick_sort(t3,0,len(t3)-1)
    print(t1, t2, t3)

    print("\n--- Performance (ms) ---")
    for n in [1000, 5000, 10000]:
        r, s, rev = generate(n)
        print(f"\nSize={n}")
        print("Random :", measure(insertion_sort,r), measure(merge_sort,r), measure(quick_sort,r,True))
        print("Sorted :", measure(insertion_sort,s), measure(merge_sort,s), measure(quick_sort,s,True))
        print("Reverse:", measure(insertion_sort,rev), measure(merge_sort,rev), measure(quick_sort,rev,True))