# 🏆 Tournament max-winner tree

Sorts integers in descending order with a tournament tree (coursework, C): build the tree, take the winner from the root, remove it, replay that branch.

```bash
gcc main.c tournamentMaxWin.c -o tournament -lm && ./tournament
```

Needs a POSIX-style `sys/time.h` (Linux, macOS or MinGW). The input array is hard-coded in `main.c`; the program also prints timings.
