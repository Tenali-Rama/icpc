Rooted Tree Graph Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:2510

Expand

[Prev](/problems/null)[Next](/problems/CUTSQRS)

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Rooted Tree Graph

Suppose that we have a rooted tree TTT with vertices 1,…,n1, \ldots, n1,…,n. We construct an undirected ancestor graph GGG of TTT with the same set of vertices. A pair of distinct vertices v,uv, uv,u is adjacent in GGG if and only if vvv is an ancestor of uuu in TTT, or vice versa.

You are given a graph GGG with nnn vertices. Construct any rooted tree TTT such that GGG is the ancestor graph of TTT, or determine that no such TTT exists.

### Input Format

* The first line contains a single integer QQQ, the number of test cases. QQQ test case descriptions follow.
* Each test case description starts with a line containing two integers, nnn and mmm, the number of vertices and edges of the graph GGG respectively.
* The iii-th of the following mmm lines describes the iii-th edge of GGG. It contains two integers, ui,viu\_i, v\_iui​,vi​ (1≤ui,vi≤n1 \leq u\_i, v\_i \leq n1≤ui​,vi​≤n), the endpoints of the iii-th edge.

### Output Format

For each test case:

* If there is no suitable rooted tree TTT, print a single line containing the word `NO`.
* Otherwise, on the first line print `YES`, and in the next line, print nnn integers p1,…,pnp\_1, \ldots, p\_np1​,…,pn​ describing the tree TTT. pip\_ipi​ should be equal to the index of the parent vertex of iii, or 000 if vertex iii is the root. The numbers should describe a valid rooted tree, that is, there should be exactly one root vertex which should be an ancestor of any other vertex. If there are multiple suitable trees, output any of them.

### Constraints

* 1≤Q≤1051 \leq Q \leq 10^51≤Q≤105
* 1≤n≤1051 \leq n \leq 10^51≤n≤105
* 0≤m≤1050 \leq m \leq 10^50≤m≤105
* The sum of nnn over all testcases doesn't exceed 5⋅1055 \cdot 10^55⋅105
* The sum of mmm over all testcases doesn't exceed 5⋅1055 \cdot 10^55⋅105
* The graphs described in the input do not contain self-loops or multiple edges.

### Sample 1:

Input

Output

```
5
1 0
3 2
1 2
2 3
3 3
1 2
1 3
2 3
4 2
1 4
2 3
7 10
1 2
1 3
2 4
2 5
3 6
3 7
1 4
1 5
1 6
1 7
```

```
YES
0 
YES
2 0 2 
YES
0 1 2 
NO
YES
0 1 1 2 2 3 3
```

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[jtnydv25](https://www.codechef.com/users/jtnydv25)

C++

​

1

2

3

4

5

6

7

8

#include <bits/stdc++.h>

using namespace std;

int main() {

// your code goes here

}

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

### Test against Custom Input

5
1 0
3 2
1 2
2 3
3 3
1 2
1 3
2 3
4 2
1 4
2 3
7 10
1 2
1 3
2 4
2 5
3 6
3 7
1 4
1 5
1 6
1 7

Visualize Code

RunSubmit