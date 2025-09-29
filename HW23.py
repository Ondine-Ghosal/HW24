def find_flips(arr):
    flips = []
    n = len(arr)
    
    flip_start = None
    for i in range(n):
        if arr[i] == 1:
            if flip_start is None:
                flip_start = i
        elif arr[i] == 0 and flip_start is not None:
            flips.append(f"From {flip_start} to {i-1}")
            flip_start = None
    if flip_start is not None:
        flips.append(f"From {flip_start} to {n-1}")
    
    flip_start = None
    for i in range(n):
        if arr[i] == 0:
            if flip_start is None:
                flip_start = i
        elif arr[i] == 1 and flip_start is not None:
            flips.append(f"From {flip_start} to {i-1}")
            flip_start = None
    if flip_start is not None:
        flips.append(f"From {flip_start} to {n-1}")
    
    return flips

arr = [0, 1, 1, 0, 0, 0, 1, 1, 1]
result = find_flips(arr)
print("Flips needed to convert all to 0 or 1:")
for flip in result:
    print(flip)
