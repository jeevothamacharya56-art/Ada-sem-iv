def iteration_binary(num,tar):
    low = 0
    high = len(num) - 1

    while low <= high:
        mid = (low + high) // 2

        if num[mid] == tar:
            return mid
        elif num[mid] < tar:
            low = mid + 1
        else:
            high = mid - 1

    return -1
a=[1,3,7,9,11]
print("found in the position:",(iteration_binary(a,9)))