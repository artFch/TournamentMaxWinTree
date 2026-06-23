from tournament_max_win import (
    INT_MIN,
    Create,
    DeleteRoundWinner,
    PrintLeaves,
    period,
)


def main():
    array = [844, 585, 219, 238, 87, 310, 737, 295, 512, 325,
             466, 651, 921, 511, 657, 128, 422, 92, 790, 492]
    # int array[] = {17,4,1,5,3,10,14,6};
    # k = 10000
    # array = [i + 1 for i in range(k)]
    count = len(array)              # number of elements
    print("capacity = %d" % count)

    begin = period()
    root = Create(count, array)
    end = period()
    print("\nTime for adding %d elements: %.6f" % (count, end - begin))
    print("\n\nSource array: ", end="")
    begin = period()
    # PrintLeaves(root)
    end = period()
    print("\nTime for find leaves %d elements: %.6f" % (count, end - begin))
    # print("\nPrintLeaves\n")
    # PrintLeaves(root)
    # print("\nroot->key = %d" % root.key)

    sortarray = [0] * count
    begin = period()

    i = 0
    # sortarray[0] = root.key
    while root.key != INT_MIN:
        sortarray[i] = root.key
        DeleteRoundWinner(root, root)
        i += 1
    end = period()
    # print("\nPrintLeaves,again\n")
    # PrintLeaves(root)
    print("\nTime for sorting %d elements: %f" % (count, end - begin))
    print("\nSource array: ", end="")

    for i in range(count):
        print("%d " % array[i], end="")
    print("\nSorted array: ", end="")
    for i in range(count):
        print("%d " % sortarray[i], end="")
    print("\nLargest element: ", end="")
    print("\nsortarray[0] = %d" % sortarray[0])

    return 0


if __name__ == "__main__":
    main()
