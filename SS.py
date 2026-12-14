def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def jump_search(arr, target):
    n = len(arr)
    step = int(n ** 0.5)
    prev = 0
    while arr[min(step, n) - 1] < target:
        prev = step
        step += int(n ** 0.5)
        if prev >= n:
            return -1
    while arr[prev] < target:
        prev += 1
        if prev == min(step, n):
            return -1
    if arr[prev] == target:
        return prev
    return -1

def bubble_sort(items):
    count = len(items)
    for step in range(count):
        swapped = False
        for idx in range(0, count - step - 1):
            if items[idx] > items[idx + 1]:
                items[idx], items[idx + 1] = items[idx + 1], items[idx]
                swapped = True
        if not swapped:
            break
    return items

def selection_sort(items):
    for pos in range(len(items)):
        smallest = pos
        for scan in range(pos + 1, len(items)):
            if items[scan] < items[smallest]:
                smallest = scan
        items[pos], items[smallest] = items[smallest], items[pos]
    return items

def insertion_sort(items):
    for step in range(1, len(items)):
        current = items[step]
        prev = step - 1
        while prev >= 0 and current < items[prev]:
            items[prev + 1] = items[prev]
            prev -= 1
        items[prev + 1] = current
    return items

def merge_sort(items):
    if len(items) <= 1:
        return items
    center = len(items) // 2
    left = merge_sort(items[:center])
    right = merge_sort(items[center:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]

def quick_sort(items):
    if len(items) <= 1:
        return items
    pivot = items[len(items) // 2]
    less = [val for val in items if val < pivot]
    same = [val for val in items if val == pivot]
    more = [val for val in items if val > pivot]
    return quick_sort(less) + same + quick_sort(more)

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(items):
    n = len(items)
    for i in range(n // 2 - 1, -1, -1):
        heapify(items, n, i)
    for i in range(n - 1, 0, -1):
        items[i], items[0] = items[0], items[i]
        heapify(items, i, 0)
    return items

def counting_sort(items):
    if not items:
        return items
    max_val = max(items)
    min_val = min(items)
    range_of_elements = max_val - min_val + 1
    count = [0] * range_of_elements
    output = [0] * len(items)
    for item in items:
        count[item - min_val] += 1
    for i in range(1, len(count)):
        count[i] += count[i - 1]
    for item in reversed(items):
        output[count[item - min_val] - 1] = item
        count[item - min_val] -= 1
    return output

if __name__ == "__main__":
    unsorted_data = [64, 34, 25, 12, 22, 11, 90, 5, 78, 43]
    target_val = 22

    print("Original:", unsorted_data)
    print("Bubble Sort:", bubble_sort(unsorted_data.copy()))
    print("Selection Sort:", selection_sort(unsorted_data.copy()))
    print("Insertion Sort:", insertion_sort(unsorted_data.copy()))
    print("Merge Sort:", merge_sort(unsorted_data.copy()))
    print("Quick Sort:", quick_sort(unsorted_data.copy()))
    print("Heap Sort:", heap_sort(unsorted_data.copy()))
    print("Counting Sort:", counting_sort(unsorted_data.copy()))

    sorted_data = quick_sort(unsorted_data.copy())
    print("Sorted:", sorted_data)
    print("Linear Search Index:", linear_search(unsorted_data, target_val))
    print("Binary Search Index:", binary_search(sorted_data, target_val))
    print("Jump Search Index:", jump_search(sorted_data, target_val))
