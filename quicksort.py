from typing import List, TypeVar

T = TypeVar("T")


def quicksort(items: List[T]) -> List[T]:
    """Return a sorted copy of items using quicksort."""
    arr = items[:]
    _quicksort_inplace(arr, 0, len(arr) - 1)
    return arr


def _quicksort_inplace(arr: List[T], low: int, high: int) -> None:
    if low >= high:
        return
    pivot_index = _partition(arr, low, high)
    _quicksort_inplace(arr, low, pivot_index - 1)
    _quicksort_inplace(arr, pivot_index + 1, high)


def _partition(arr: List[T], low: int, high: int) -> int:
    pivot = arr[high]
    i = low
    for j in range(low, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[high] = arr[high], arr[i]
    return i


if __name__ == "__main__":
    sample = [3, 6, 8, 10, 1, 2, 1]
    print(quicksort(sample))
