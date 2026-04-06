from __future__ import annotations

from app.algorithms.base import Algorithm
from app.models import AlgorithmMeta, Complexity, Highlight, Step


class _TreeNode:
    def __init__(self, value: int):
        self.value = value
        self.left: _TreeNode | None = None
        self.right: _TreeNode | None = None


def _build_bst(values: list[int]) -> _TreeNode | None:
    root = None
    for v in values:
        root = _bst_insert(root, v)
    return root


def _bst_insert(root: _TreeNode | None, value: int) -> _TreeNode:
    if root is None:
        return _TreeNode(value)
    if value < root.value:
        root.left = _bst_insert(root.left, value)
    else:
        root.right = _bst_insert(root.right, value)
    return root


def _serialize_tree(node: _TreeNode | None, highlighted_values: set[int] | None = None) -> dict | None:
    if node is None:
        return None
    hl = highlighted_values or set()
    return {
        "value": node.value,
        "left": _serialize_tree(node.left, highlighted_values),
        "right": _serialize_tree(node.right, highlighted_values),
        "highlighted": node.value in hl,
    }


def _collect_node_indices(node: _TreeNode | None, target_value: int, path: list[int] | None = None) -> int:
    """BFS index of a node for highlight purposes."""
    if node is None:
        return -1
    queue: list[tuple[_TreeNode, int]] = [(node, 0)]
    while queue:
        current, idx = queue.pop(0)
        if current.value == target_value:
            return idx
        if current.left:
            queue.append((current.left, 2 * idx + 1))
        if current.right:
            queue.append((current.right, 2 * idx + 2))
    return -1


class BSTInsert(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="bst-insert",
            name="BST Insert",
            category="tree",
            complexity=Complexity(
                time={"best": "O(log n)", "average": "O(log n)", "worst": "O(n)"},
                space="O(1)",
            ),
            description="Inserts a value into a Binary Search Tree by comparing with each node and going left (smaller) or right (larger).",
            interview_tips=[
                "Worst case O(n) when tree degenerates to a linked list (sorted input).",
                "Self-balancing trees (AVL, Red-Black) fix the worst case.",
                "BST property: left < root < right for all subtrees.",
            ],
        )

    def default_input(self) -> dict:
        return {"values": [5, 3, 7, 1, 4, 6, 8]}

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        values = input_data["values"]
        steps: list[Step] = []
        step_idx = 0
        root: _TreeNode | None = None

        for val in values:
            # Walk down to find insertion point
            current = root
            while current is not None:
                node_idx = _collect_node_indices(root, current.value)
                steps.append(self._step(
                    index=step_idx,
                    description=f"Comparing {val} with node {current.value}",
                    state={"root": _serialize_tree(root, {current.value})},
                    highlights=[Highlight(indices=[node_idx], color="primary", label="comparing")],
                    action="compare",
                ))
                step_idx += 1
                if val < current.value:
                    if current.left is None:
                        break
                    current = current.left
                else:
                    if current.right is None:
                        break
                    current = current.right

            root = _bst_insert(root, val)
            node_idx = _collect_node_indices(root, val)
            steps.append(self._step(
                index=step_idx,
                description=f"Inserted {val}",
                state={"root": _serialize_tree(root, {val})},
                highlights=[Highlight(indices=[node_idx], color="success", label="inserted")],
                action="insert",
            ))
            step_idx += 1

        steps.append(self._step(
            index=step_idx,
            description="All values inserted",
            state={"root": _serialize_tree(root)},
            highlights=[],
            action="done",
        ))
        return steps


class BSTSearch(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="bst-search",
            name="BST Search",
            category="tree",
            complexity=Complexity(
                time={"best": "O(1)", "average": "O(log n)", "worst": "O(n)"},
                space="O(1)",
            ),
            description="Searches for a value by comparing with each node and going left or right.",
            interview_tips=[
                "Same worst case as insert — degenerate tree is a linked list.",
                "Average case O(log n) assumes balanced tree.",
                "Iterative search is preferred over recursive to save stack space.",
            ],
        )

    def default_input(self) -> dict:
        return {"values": [5, 3, 7, 1, 4, 6, 8], "target": 4}

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        root = _build_bst(input_data["values"])
        target = input_data["target"]
        steps: list[Step] = []
        step_idx = 0
        current = root

        while current is not None:
            node_idx = _collect_node_indices(root, current.value)
            if current.value == target:
                steps.append(self._step(
                    index=step_idx,
                    description=f"Found target {target}",
                    state={"root": _serialize_tree(root, {current.value})},
                    highlights=[Highlight(indices=[node_idx], color="success", label="found")],
                    action="done",
                ))
                return steps

            direction = "left" if target < current.value else "right"
            steps.append(self._step(
                index=step_idx,
                description=f"Comparing {target} with {current.value} — go {direction}",
                state={"root": _serialize_tree(root, {current.value})},
                highlights=[Highlight(indices=[node_idx], color="primary", label="comparing")],
                action="compare",
            ))
            step_idx += 1
            current = current.left if target < current.value else current.right

        steps.append(self._step(
            index=step_idx,
            description=f"Target {target} not found",
            state={"root": _serialize_tree(root)},
            highlights=[],
            action="done",
        ))
        return steps


class InorderTraversal(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="inorder-traversal",
            name="Inorder Traversal",
            category="tree",
            complexity=Complexity(
                time={"best": "O(n)", "average": "O(n)", "worst": "O(n)"},
                space="O(h)",
            ),
            description="Visits left subtree, then root, then right subtree. For a BST, this produces sorted order.",
            interview_tips=[
                "Inorder BST traversal gives sorted output — useful to validate BST property.",
                "Iterative version uses a stack.",
                "Morris traversal does it in O(1) space.",
            ],
        )

    def default_input(self) -> dict:
        return {"values": [5, 3, 7, 1, 4]}

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        root = _build_bst(input_data["values"])
        steps: list[Step] = []
        step_idx = [0]

        def inorder(node: _TreeNode | None) -> None:
            if node is None:
                return
            inorder(node.left)
            node_idx = _collect_node_indices(root, node.value)
            steps.append(self._step(
                index=step_idx[0],
                description=f"Visit {node.value}",
                state={"root": _serialize_tree(root, {node.value})},
                highlights=[Highlight(indices=[node_idx], color="primary", label="visiting")],
                action="visit",
            ))
            step_idx[0] += 1
            inorder(node.right)

        inorder(root)

        steps.append(self._step(
            index=step_idx[0],
            description="Traversal complete",
            state={"root": _serialize_tree(root)},
            highlights=[],
            action="done",
        ))
        return steps


class PreorderTraversal(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="preorder-traversal",
            name="Preorder Traversal",
            category="tree",
            complexity=Complexity(
                time={"best": "O(n)", "average": "O(n)", "worst": "O(n)"},
                space="O(h)",
            ),
            description="Visits root, then left subtree, then right subtree. Useful for creating a copy of the tree.",
            interview_tips=[
                "Preorder + inorder can uniquely reconstruct a binary tree.",
                "Used for serializing/deserializing trees.",
                "Root is always the first element in preorder.",
            ],
        )

    def default_input(self) -> dict:
        return {"values": [5, 3, 7, 1, 4]}

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        root = _build_bst(input_data["values"])
        steps: list[Step] = []
        step_idx = [0]

        def preorder(node: _TreeNode | None) -> None:
            if node is None:
                return
            node_idx = _collect_node_indices(root, node.value)
            steps.append(self._step(
                index=step_idx[0],
                description=f"Visit {node.value}",
                state={"root": _serialize_tree(root, {node.value})},
                highlights=[Highlight(indices=[node_idx], color="primary", label="visiting")],
                action="visit",
            ))
            step_idx[0] += 1
            preorder(node.left)
            preorder(node.right)

        preorder(root)

        steps.append(self._step(
            index=step_idx[0],
            description="Traversal complete",
            state={"root": _serialize_tree(root)},
            highlights=[],
            action="done",
        ))
        return steps


class PostorderTraversal(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="postorder-traversal",
            name="Postorder Traversal",
            category="tree",
            complexity=Complexity(
                time={"best": "O(n)", "average": "O(n)", "worst": "O(n)"},
                space="O(h)",
            ),
            description="Visits left subtree, then right subtree, then root. Useful for deleting a tree.",
            interview_tips=[
                "Postorder is used when you need to process children before parent (e.g., delete, evaluate expression tree).",
                "Root is always the last element in postorder.",
                "Postorder + inorder can uniquely reconstruct a binary tree.",
            ],
        )

    def default_input(self) -> dict:
        return {"values": [5, 3, 7, 1, 4]}

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        root = _build_bst(input_data["values"])
        steps: list[Step] = []
        step_idx = [0]

        def postorder(node: _TreeNode | None) -> None:
            if node is None:
                return
            postorder(node.left)
            postorder(node.right)
            node_idx = _collect_node_indices(root, node.value)
            steps.append(self._step(
                index=step_idx[0],
                description=f"Visit {node.value}",
                state={"root": _serialize_tree(root, {node.value})},
                highlights=[Highlight(indices=[node_idx], color="primary", label="visiting")],
                action="visit",
            ))
            step_idx[0] += 1

        postorder(root)

        steps.append(self._step(
            index=step_idx[0],
            description="Traversal complete",
            state={"root": _serialize_tree(root)},
            highlights=[],
            action="done",
        ))
        return steps
