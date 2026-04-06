from app.algorithms.tree import BSTInsert, BSTSearch, InorderTraversal, PreorderTraversal, PostorderTraversal


def test_bst_insert_returns_steps():
    algo = BSTInsert()
    result = algo.run({"values": [5, 3, 7, 1, 4]})
    assert len(result) > 0
    last = result[-1]
    assert "root" in last.state


def test_bst_search_returns_steps():
    algo = BSTSearch()
    result = algo.run({"values": [5, 3, 7, 1, 4], "target": 4})
    assert len(result) > 0
    # Should find the target
    found = any("found" in s.description.lower() or s.action == "done" for s in result)
    assert found


def test_inorder_traversal():
    algo = InorderTraversal()
    result = algo.run({"values": [5, 3, 7, 1, 4]})
    assert len(result) > 0
    # Inorder of BST built from [5,3,7,1,4] should visit: 1,3,4,5,7
    visit_order = [s.description.split()[-1] for s in result if s.action == "visit"]
    # The visited node values in order
    assert visit_order == ["1", "3", "4", "5", "7"]


def test_preorder_traversal():
    algo = PreorderTraversal()
    result = algo.run({"values": [5, 3, 7, 1, 4]})
    assert len(result) > 0


def test_postorder_traversal():
    algo = PostorderTraversal()
    result = algo.run({"values": [5, 3, 7, 1, 4]})
    assert len(result) > 0


def test_all_tree_have_meta():
    for cls in [BSTInsert, BSTSearch, InorderTraversal, PreorderTraversal, PostorderTraversal]:
        meta = cls().meta()
        assert meta.category == "tree"
        assert meta.id
        assert len(meta.interview_tips) > 0


def test_all_tree_have_default_input():
    for cls in [BSTInsert, BSTSearch, InorderTraversal, PreorderTraversal, PostorderTraversal]:
        default = cls().default_input()
        assert "values" in default
