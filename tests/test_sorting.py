from app.algorithms.sorting import (
    BubbleSort,
    InsertionSort,
    MergeSort,
    QuickSort,
    SelectionSort,
)


def test_bubble_sort_returns_steps():
    algo = BubbleSort()
    result = algo.run([5, 3, 1])
    assert len(result) > 0
    last_step = result[-1]
    assert last_step.state["array"] == [1, 3, 5]


def test_bubble_sort_step_structure():
    algo = BubbleSort()
    result = algo.run([3, 1])
    step = result[0]
    assert step.index == 0
    assert isinstance(step.description, str)
    assert len(step.description) > 0
    assert step.action in ("compare", "swap")
    assert "array" in step.state
    assert isinstance(step.highlights, list)


def test_selection_sort_sorts():
    algo = SelectionSort()
    result = algo.run([64, 25, 12])
    last_step = result[-1]
    assert last_step.state["array"] == [12, 25, 64]


def test_insertion_sort_sorts():
    algo = InsertionSort()
    result = algo.run([12, 11, 13, 5])
    last_step = result[-1]
    assert last_step.state["array"] == [5, 11, 12, 13]


def test_merge_sort_sorts():
    algo = MergeSort()
    result = algo.run([38, 27, 43, 3])
    last_step = result[-1]
    assert last_step.state["array"] == [3, 27, 38, 43]


def test_quick_sort_sorts():
    algo = QuickSort()
    result = algo.run([10, 7, 8, 9, 1, 5])
    last_step = result[-1]
    assert last_step.state["array"] == [1, 5, 7, 8, 9, 10]


def test_all_sorting_have_meta():
    for cls in [BubbleSort, SelectionSort, InsertionSort, MergeSort, QuickSort]:
        meta = cls().meta()
        assert meta.id
        assert meta.name
        assert meta.category == "sorting"
        assert meta.complexity.space
        assert len(meta.interview_tips) > 0


def test_all_sorting_have_default_input():
    for cls in [BubbleSort, SelectionSort, InsertionSort, MergeSort, QuickSort]:
        default = cls().default_input()
        assert isinstance(default, list)
        assert len(default) > 0
