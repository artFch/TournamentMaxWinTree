"""Tournament max-win tree.

A faithful Python rewrite of the original C implementation
(tournamentMaxWin.c / tournamentMaxWin.h). The working logic is kept
identical; only the language and the comments (now in English) differ.
"""

import math
import time

# Sentinel "minus infinity" key, equal to the C INT_MIN (32-bit signed int).
INT_MIN = -2147483648


class TournamentTree:
    """A node of the tournament tree (the C `tTree` struct)."""

    def __init__(self, depth):
        self.key = INT_MIN          # node key
        self.right = None           # pointer to the right child node
        self.left = None            # pointer to the left child node
        self.depth = depth          # depth of the node


def Create(count, array):
    """Create the tree by invoking the recursive builder."""
    tree_depth = Ceil(count)        # the depth the resulting tree will have
    print("tree_depth = %d" % tree_depth)
    root = InitNode(0)              # create the root
    i = [0]                         # level/index starts at 0 (boxed so it is shared by reference)
    if count == 0:
        return root
    InitDFS(root, tree_depth, array, i, count)  # enter recursion: build the tree and fill it
    return root


def InitNode(depth):
    """Initialize a leaf/node with key INT_MIN (int -inf)."""
    node = TournamentTree(depth)
    node.left = None
    node.right = None
    node.key = INT_MIN
    node.depth = depth
    return node


def InitDFS(node, tree_depth, array, i, count):
    """Recursively create nodes and fill the leaves with the participants' weights."""
    if tree_depth != node.depth:                # while we have not reached the leaves yet
        node.left = InitNode(node.depth + 1)
        node.right = InitNode(node.depth + 1)
        InitDFS(node.left, tree_depth, array, i, count)   # recurse into the left child
        if i[0] == count:                       # values are exhausted but leaves are not
            node.key = node.left.key
            node.right = None
            return
        InitDFS(node.right, tree_depth, array, i, count)  # recurse into the right child
        if node.left.key > node.right.key:
            node.key = node.left.key
        else:
            node.key = node.right.key
    if i[0] < count:                            # fill the leaf
        if tree_depth == node.depth:
            node.key = array[i[0]]
            i[0] = i[0] + 1


def DeleteRoundWinner(node, parent):
    """Delete the current winner and determine the new one."""
    if node.left is not None and node.key == node.left.key:
        node.key = INT_MIN
        DeleteRoundWinner(node.left, node)

    if node.right is not None and node.key == node.right.key:
        node.key = INT_MIN
        DeleteRoundWinner(node.right, node)

    if node.left is None and node.right is None:    # reached the target leaf
        node.key = INT_MIN
        if parent.left is not None and parent.left.key == INT_MIN:    # remove it if it is the parent's left child
            parent.left = None
        elif parent.right is not None and parent.right.key == INT_MIN:  # remove it if it is the parent's right child
            parent.right = None
        return
    # Depending on the situation, a new winner is determined.
    if node.right is None:
        node.key = node.left.key
        return
    elif node.left is None:
        node.key = node.right.key
        return

    if node.right.key > node.left.key:
        node.key = node.right.key
    elif node.left.key > node.right.key:
        node.key = node.left.key


def Ceil(n):
    """Return the (rounded-up) depth of the tree."""
    return int(math.ceil(math.log2(n)))


def period():
    """Helper used to measure the algorithm's running time."""
    return time.time()


def PrintLeaves(node):
    """Traverse the tree depth-first and print the values stored in the leaves."""
    if node.left is None and node.right is None:
        print("%d " % node.key, end="")
        return
    if node.left is not None:
        PrintLeaves(node.left)

    if node.right is not None:
        PrintLeaves(node.right)
