# R24-T006 — AVL traversal contract

Baseline revision: `bd1d152f9ec7331c69be662831610b003b10fc7a`
Source: `algorithms/data_structures/avl_tree.py`

## Source-derived preconditions and behavior

| Contract | Source line | Statement |
|---|---|---|
| Empty initial tree | L13 | `self.node = None` |
| Initial height | L14, L72 | `self.height = -1` |
| Initial balance | L15, L88 | `self.balance = 0` |
| Left subtree initialized | L25 | `self.node.left = AvlTree()` |
| Right subtree initialized | L26 | `self.node.right = AvlTree()` |
| Smaller keys inserted left | L27 | `elif key < self.node.val:` |
| Larger keys inserted right | L29 | `elif key > self.node.val:` |
| Duplicate keys not inserted | L31 | `self.re_balance()` |
| Fresh result list | L118 | `result = []` |
| Empty-tree return | L121, L126 | `return result` |
| Left subtree traversal | L123 | `result.extend(self.node.left.in_order_traverse())` |
| Current node traversal | L124 | `result.append(self.node.val)` |
| Right subtree traversal | L125 | `result.extend(self.node.right.in_order_traverse())` |

## Preconditions

- Start with an initialized AvlTree.
- Populate it through insert() using comparable integer keys.
- Do not manually corrupt internal node references.
- Equal keys do not enter either insertion branch.

## Expected behavior

- Empty traversal returns a fresh empty list.
- Populated traversal returns ascending unique keys.
- Repeated traversals produce equal but independent lists.
- Traversal leaves structure, node identity, height and balance unchanged.
- Modifying the returned list does not modify the tree.

## Independent oracle

Expected traversal is computed using sorted(set(values)).
Thirty deterministic fixtures cover empty trees, duplicates,
negative integers, rotation patterns and seeded random inputs.

## Commit chronology

The original refactoring was committed in `bd5913483183f59a15712e43c33df5f8a66f2db9`.
This follow-up explicitly restores the original implementation,
adds regression tests and captures baseline results before
reapplying the refactoring in a later commit.
This is a transparent replay, not proof of the original
historical test-writing order.

## Commands

- python3 work/R24-T006/check.py baseline
- python3 work/R24-T006/check.py
- python3 work/R24-T006/check.py evidence

Evidence is the default mode. Test failures produce a non-zero exit.
