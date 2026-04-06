from __future__ import annotations

from app.algorithms.base import Algorithm
from app.models import AlgorithmMeta, Complexity, Highlight, Step


class BubbleSort(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="bubble-sort",
            name="Bubble Sort",
            category="sorting",
            complexity=Complexity(
                time={"best": "O(n)", "average": "O(n²)", "worst": "O(n²)"},
                space="O(1)",
            ),
            description="Repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order.",
            interview_tips=[
                "Rarely asked directly, but understanding it helps explain why better sorts exist.",
                "Best case O(n) when array is already sorted (with early exit optimization).",
            ],
        )

    def default_input(self) -> list:
        return [5, 3, 8, 1, 9, 2, 7]

    def run(self, input_data: list | dict) -> list[Step]:
        arr = list(input_data) if isinstance(input_data, list) else list(input_data)
        steps: list[Step] = []
        n = len(arr)
        step_idx = 0

        for i in range(n):
            for j in range(0, n - i - 1):
                steps.append(self._step(
                    index=step_idx,
                    description=f"Comparing elements at index {j} and {j + 1}",
                    state={"array": list(arr)},
                    highlights=[
                        Highlight(indices=[j, j + 1], color="primary", label="comparing"),
                    ],
                    action="compare",
                ))
                step_idx += 1

                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    steps.append(self._step(
                        index=step_idx,
                        description=f"Swapped {arr[j + 1]} and {arr[j]}",
                        state={"array": list(arr)},
                        highlights=[
                            Highlight(indices=[j, j + 1], color="danger", label="swapped"),
                        ],
                        action="swap",
                    ))
                    step_idx += 1

        steps.append(self._step(
            index=step_idx,
            description="Array is sorted",
            state={"array": list(arr)},
            highlights=[Highlight(indices=list(range(n)), color="success", label="sorted")],
            action="done",
        ))
        return steps


class SelectionSort(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="selection-sort",
            name="Selection Sort",
            category="sorting",
            complexity=Complexity(
                time={"best": "O(n²)", "average": "O(n²)", "worst": "O(n²)"},
                space="O(1)",
            ),
            description="Finds the minimum element from the unsorted part and puts it at the beginning.",
            interview_tips=[
                "Always O(n²) — no best-case optimization like bubble sort.",
                "Minimizes swaps: exactly n-1 swaps in worst case.",
            ],
        )

    def default_input(self) -> list:
        return [64, 25, 12, 22, 11]

    def run(self, input_data: list | dict) -> list[Step]:
        arr = list(input_data)
        steps: list[Step] = []
        n = len(arr)
        step_idx = 0

        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                steps.append(self._step(
                    index=step_idx,
                    description=f"Comparing index {j} with current min at index {min_idx}",
                    state={"array": list(arr)},
                    highlights=[
                        Highlight(indices=[j], color="primary", label="current"),
                        Highlight(indices=[min_idx], color="secondary", label="min"),
                    ],
                    action="compare",
                ))
                step_idx += 1
                if arr[j] < arr[min_idx]:
                    min_idx = j

            if min_idx != i:
                arr[i], arr[min_idx] = arr[min_idx], arr[i]
                steps.append(self._step(
                    index=step_idx,
                    description=f"Swapped index {i} and {min_idx}",
                    state={"array": list(arr)},
                    highlights=[
                        Highlight(indices=[i, min_idx], color="danger", label="swapped"),
                    ],
                    action="swap",
                ))
                step_idx += 1

        steps.append(self._step(
            index=step_idx,
            description="Array is sorted",
            state={"array": list(arr)},
            highlights=[Highlight(indices=list(range(n)), color="success", label="sorted")],
            action="done",
        ))
        return steps


class InsertionSort(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="insertion-sort",
            name="Insertion Sort",
            category="sorting",
            complexity=Complexity(
                time={"best": "O(n)", "average": "O(n²)", "worst": "O(n²)"},
                space="O(1)",
            ),
            description="Builds the sorted array one item at a time by inserting each element into its correct position.",
            interview_tips=[
                "Best for small or nearly sorted arrays.",
                "Online algorithm — can sort as data arrives.",
                "Used as the base case in hybrid sorts like Timsort.",
            ],
        )

    def default_input(self) -> list:
        return [12, 11, 13, 5, 6]

    def run(self, input_data: list | dict) -> list[Step]:
        arr = list(input_data)
        steps: list[Step] = []
        n = len(arr)
        step_idx = 0

        for i in range(1, n):
            key = arr[i]
            j = i - 1
            steps.append(self._step(
                index=step_idx,
                description=f"Picking element {key} at index {i} to insert",
                state={"array": list(arr)},
                highlights=[Highlight(indices=[i], color="primary", label="key")],
                action="compare",
            ))
            step_idx += 1

            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                steps.append(self._step(
                    index=step_idx,
                    description=f"Shifting {arr[j + 1]} right from index {j} to {j + 1}",
                    state={"array": list(arr)},
                    highlights=[
                        Highlight(indices=[j + 1], color="danger", label="shifted"),
                    ],
                    action="swap",
                ))
                step_idx += 1
                j -= 1

            arr[j + 1] = key
            steps.append(self._step(
                index=step_idx,
                description=f"Inserted {key} at index {j + 1}",
                state={"array": list(arr)},
                highlights=[Highlight(indices=[j + 1], color="success", label="inserted")],
                action="insert",
            ))
            step_idx += 1

        steps.append(self._step(
            index=step_idx,
            description="Array is sorted",
            state={"array": list(arr)},
            highlights=[Highlight(indices=list(range(n)), color="success", label="sorted")],
            action="done",
        ))
        return steps


class MergeSort(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="merge-sort",
            name="Merge Sort",
            category="sorting",
            complexity=Complexity(
                time={"best": "O(n log n)", "average": "O(n log n)", "worst": "O(n log n)"},
                space="O(n)",
            ),
            description="Divides the array in half, recursively sorts each half, then merges the sorted halves.",
            interview_tips=[
                "Guaranteed O(n log n) — no worst-case degradation.",
                "Stable sort — preserves relative order of equal elements.",
                "Preferred for linked lists (no random access needed).",
            ],
        )

    def default_input(self) -> list:
        return [38, 27, 43, 3, 9, 82, 10]

    def run(self, input_data: list | dict) -> list[Step]:
        arr = list(input_data)
        steps: list[Step] = []
        step_idx = [0]  # mutable counter for nested calls

        def merge_sort(arr: list[int], left: int, right: int) -> None:
            if left >= right:
                return
            mid = (left + right) // 2

            steps.append(self._step(
                index=step_idx[0],
                description=f"Dividing array from index {left} to {right} (mid={mid})",
                state={"array": list(arr)},
                highlights=[Highlight(indices=list(range(left, right + 1)), color="primary", label="dividing")],
                action="compare",
            ))
            step_idx[0] += 1

            merge_sort(arr, left, mid)
            merge_sort(arr, mid + 1, right)

            # Merge
            temp = []
            i, j = left, mid + 1
            while i <= mid and j <= right:
                if arr[i] <= arr[j]:
                    temp.append(arr[i])
                    i += 1
                else:
                    temp.append(arr[j])
                    j += 1
            while i <= mid:
                temp.append(arr[i])
                i += 1
            while j <= right:
                temp.append(arr[j])
                j += 1

            for k, val in enumerate(temp):
                arr[left + k] = val

            steps.append(self._step(
                index=step_idx[0],
                description=f"Merged indices {left} to {right}: {temp}",
                state={"array": list(arr)},
                highlights=[Highlight(indices=list(range(left, right + 1)), color="success", label="merged")],
                action="swap",
            ))
            step_idx[0] += 1

        merge_sort(arr, 0, len(arr) - 1)

        steps.append(self._step(
            index=step_idx[0],
            description="Array is sorted",
            state={"array": list(arr)},
            highlights=[Highlight(indices=list(range(len(arr))), color="success", label="sorted")],
            action="done",
        ))
        return steps


class QuickSort(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="quick-sort",
            name="Quick Sort",
            category="sorting",
            complexity=Complexity(
                time={"best": "O(n log n)", "average": "O(n log n)", "worst": "O(n²)"},
                space="O(log n)",
            ),
            description="Picks a pivot element and partitions the array so smaller elements go left and larger go right, then recurses.",
            interview_tips=[
                "Worst case O(n²) with bad pivot choice (already sorted array + first element pivot).",
                "In practice, faster than merge sort due to cache locality.",
                "Not stable — relative order of equal elements may change.",
            ],
        )

    def default_input(self) -> list:
        return [10, 7, 8, 9, 1, 5]

    def run(self, input_data: list | dict) -> list[Step]:
        arr = list(input_data)
        steps: list[Step] = []
        step_idx = [0]

        def quick_sort(arr: list[int], low: int, high: int) -> None:
            if low >= high:
                return

            pivot = arr[high]
            steps.append(self._step(
                index=step_idx[0],
                description=f"Pivot chosen: {pivot} at index {high}",
                state={"array": list(arr)},
                highlights=[Highlight(indices=[high], color="secondary", label="pivot")],
                action="compare",
            ))
            step_idx[0] += 1

            i = low - 1
            for j in range(low, high):
                steps.append(self._step(
                    index=step_idx[0],
                    description=f"Comparing {arr[j]} at index {j} with pivot {pivot}",
                    state={"array": list(arr)},
                    highlights=[
                        Highlight(indices=[j], color="primary", label="current"),
                        Highlight(indices=[high], color="secondary", label="pivot"),
                    ],
                    action="compare",
                ))
                step_idx[0] += 1

                if arr[j] < pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    if i != j:
                        steps.append(self._step(
                            index=step_idx[0],
                            description=f"Swapped {arr[i]} and {arr[j]}",
                            state={"array": list(arr)},
                            highlights=[Highlight(indices=[i, j], color="danger", label="swapped")],
                            action="swap",
                        ))
                        step_idx[0] += 1

            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            steps.append(self._step(
                index=step_idx[0],
                description=f"Pivot {pivot} placed at index {i + 1}",
                state={"array": list(arr)},
                highlights=[Highlight(indices=[i + 1], color="success", label="pivot placed")],
                action="swap",
            ))
            step_idx[0] += 1

            quick_sort(arr, low, i)
            quick_sort(arr, i + 2, high)

        quick_sort(arr, 0, len(arr) - 1)

        steps.append(self._step(
            index=step_idx[0],
            description="Array is sorted",
            state={"array": list(arr)},
            highlights=[Highlight(indices=list(range(len(arr))), color="success", label="sorted")],
            action="done",
        ))
        return steps
