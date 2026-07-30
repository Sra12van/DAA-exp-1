import tkinter as tk
from tkinter import messagebox


def interpolation_search(numbers, target):
    """Return the index and number of comparisons using interpolation search."""
    low, high = 0, len(numbers) - 1
    comparisons = 0

    while low <= high and numbers[low] <= target <= numbers[high]:
        comparisons += 1

        if numbers[low] == numbers[high]:
            return (low if numbers[low] == target else -1), comparisons

        position = low + int(
            (target - numbers[low]) * (high - low)
            / (numbers[high] - numbers[low])
        )

        if numbers[position] == target:
            return position, comparisons
        if numbers[position] < target:
            low = position + 1
        else:
            high = position - 1

    return -1, comparisons


def binary_search(numbers, target):
    """Return the index and number of comparisons using binary search."""
    low, high = 0, len(numbers) - 1
    comparisons = 0

    while low <= high:
        comparisons += 1
        middle = (low + high) // 2

        if numbers[middle] == target:
            return middle, comparisons
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1

    return -1, comparisons


def search_numbers():
    try:
        numbers = [int(value.strip()) for value in numbers_entry.get().split(",")]
        target = int(target_entry.get())
    except ValueError:
        messagebox.showerror("Invalid input", "Enter integers separated by commas.")
        return

    if not numbers:
        messagebox.showerror("Invalid input", "Enter at least one number.")
        return
    if numbers != sorted(numbers):
        messagebox.showerror("Invalid input", "Please enter the numbers in sorted order.")
        return

    interpolation_index, interpolation_comparisons = interpolation_search(numbers, target)
    binary_index, binary_comparisons = binary_search(numbers, target)

    result_label.config(
        text=(
            f"Interpolation Search: index = {interpolation_index}, "
            f"comparisons = {interpolation_comparisons}\n"
            f"Binary Search:          index = {binary_index}, "
            f"comparisons = {binary_comparisons}"
        )
    )


root = tk.Tk()
root.title("Search Algorithm Comparison")
root.geometry("620x280")
root.resizable(False, False)

tk.Label(root, text="Search Algorithm Comparison", font=("Arial", 16, "bold")).pack(pady=(18, 12))

tk.Label(root, text="Sorted numbers (separate with commas):").pack()
numbers_entry = tk.Entry(root, width=70)
numbers_entry.pack(pady=5)
numbers_entry.insert(0, "2, 5, 10, 15, 23, 35, 48, 60, 75, 90, 105, 120")

tk.Label(root, text="Number to search:").pack(pady=(8, 0))
target_entry = tk.Entry(root, width=15)
target_entry.pack(pady=5)
target_entry.insert(0, "35")

tk.Button(root, text="Search", command=search_numbers, width=16).pack(pady=10)

result_label = tk.Label(root, text="Click Search to view the result.", justify="left", font=("Arial", 10))
result_label.pack(pady=8)

root.mainloop()
