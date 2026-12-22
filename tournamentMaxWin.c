#include "tournamentMaxWin.h"

tTree* Create(int count, int* array) // build the tree by calling the recursive function
{
    int tree_depth = Ceil(count); // depth of the resulting tree
    printf("tree_depth = %d\n", tree_depth);
    tTree* root = InitNode(0); // create the root
    int i = 0; // start at level 0
    if (count == 0) {
        return root;
    }
    InitDFS(root, tree_depth, array, &i, count); // recurse: build the tree and fill it
    return root;
}

tTree* InitNode(int depth) // initialise a node
{
    tTree* node = malloc(sizeof(tTree));
    node->left = NULL;
    node->right = NULL;
    node->key = -2147483648;
    node->depth = depth;
    return node;
}

void InitDFS(tTree* node, int tree_depth, int* array, int* i, int count) // recursively create nodes and fill them with the participants' values
{
    if (tree_depth != node->depth) { // until we reach the leaves
        node->left = InitNode(node->depth + 1);
        node->right = InitNode(node->depth + 1);
        InitDFS(node->left, tree_depth, array, i, count); // recurse left
        if (*i == count) { // values ran out but leaves remain
            node->key = node->left->key;
            free(node->right);
            node->right = NULL;
            return; 
        }
        InitDFS(node->right, tree_depth, array, i, count); // recurse right
        if (node->left->key > node->right->key) {
            node->key = node->left->key;
        } else {
            node->key = node->right->key;
        }
    }
    if (*i < count) { // fill the leaf
        if (tree_depth == node->depth) {
            node->key = array[*i];
            *i = *i + 1;
        }
    }
}

void DeleteRoundWinner(tTree* node, tTree* parent) // remove the current winner and determine the new one
{
    if (node->left != NULL && node->key == node->left->key) {
        node->key = -2147483648;
        DeleteRoundWinner(node->left, node);
    }

    if (node->right != NULL && node->key == node->right->key) {
        node->key = -2147483648;
        DeleteRoundWinner(node->right, node);
    }

    if (node->left == NULL && node->right == NULL) { // reached the target leaf
        node->key = -2147483648;
        if (parent->left != NULL && parent->left->key == -2147483648) { // remove it if it is the parent's left child
            free(parent->left);
            parent->left = NULL;
        } else if (parent->right != NULL && parent->right->key == -2147483648) { // remove it if it is the parent's right child
            free(parent->right);
            parent->right = NULL;
        }
        return;
    }
    /* Pick the new winner depending on the situation */
    if (node->right == NULL) {
        node->key = node->left->key;
        return;
    } else if (node->left == NULL) {
        node->key = node->right->key;
        return;
    }

    if (node->right->key > node->left->key) {
        node->key = node->right->key;
    } else if (node->left->key > node->right->key) {
        node->key = node->left->key;
    }
}

int Ceil(int n) // returns the tree depth
{
    return ceil(log2f(n));
}

double period() // used to time the algorithm
{
    struct timeval t;
    gettimeofday(&t, NULL);
    return (double)t.tv_sec + (double)t.tv_usec * 1E-6;
}

void PrintLeaves(tTree* node) // depth-first traversal that prints the leaf values
{
    if (node->left == NULL && node->right == NULL) {
        printf("%d ", node->key);
        return;
    }
    if (node->left != NULL) {
        PrintLeaves(node->left);
    }

    if (node->right != NULL) {
        PrintLeaves(node->right);
    }
}