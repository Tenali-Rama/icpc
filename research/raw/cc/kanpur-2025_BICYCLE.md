B - Bicycle Coloring Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### B - Bicycle Coloring

You are given a **bicycle wheel graph**.

A bicycle wheel graph consists of the following components:

* A simple cycle, i.e., a cycle with no repeated vertices except the first and last.
* Several *spokes*, where each spoke is a simple path consisting of at least one edge that connects a vertex on the cycle to the central node.  
  Further, every vertex on the spoke other than the central node and the cycle vertex must have degree exactly equal to 222.
* Each vertex on the cycle is connected to at most one spoke.
* There is at least one spoke in the graph.

More formally, a bicycle wheel graph is a graph that can be decomposed into two parts:

* A simple cycle (v1,v2,…,vk)(v\_1, v\_2, \ldots, v\_k)(v1​,v2​,…,vk​) of length k≥3k \ge 3k≥3.
* A *rooted* tree, with the root being a special vertex v∗v^{\*}v∗ (this is the central node described above), that satisfies the following properties:
  + The tree has at least one edge.
  + For any pair of leaf vertices (x,y)(x, y)(x,y) in the tree such that x≠yx \neq yx=y, the unique simple path between xxx and yyy in the tree contains the root v∗v^{\*}v∗.
* The tree and the cycle have the following interactions:
  + Every edge of the graph must belong to either the cycle or the rooted tree, but not to both.
  + Every leaf vertex of the tree must lie on the cycle, i.e. must equal one of the vertices viv\_ivi​.  
    Note that the vertex v∗v^{\*}v∗ is not considered to be a leaf, even if it has degree 111.
  + Every non-leaf vertex of the tree, including v∗v^{\*}v∗, does not lie on the cycle.

You can also refer to the images in the explanation section for more clarity.

---

The graph is provided as input, but you are not given any information about which node is the central node or which edges belong to the spokes.

Your task is to color the graph using the minimum possible number of colors such that no two adjacent nodes share the same color. Additionally, you must output the color assigned to each node.

### Input Format

* The first line contains a single integer ttt, denoting the number of test cases.
* For each test case:
  + The first line contains two integers nnn and mmm, denoting the number of nodes and edges in the graph.
  + The next mmm lines each contain two integers uuu and vvv, denoting an edge between nodes uuu and vvv.

### Output Format

For each test case, output two lines:

The first line contains a single integer xxx, the minimum number of colors needed to color the graph such that no two adjacent nodes have the same color.

The second line contains nnn integers c1,c2,…,cnc\_1, c\_2, \ldots, c\_nc1​,c2​,…,cn​ (1≤ci≤x1 \le c\_i \le x1≤ci​≤x), the color assigned to node iii, where cic\_ici​ denotes the color of node iii.

If there are multiple valid colorings, you can output any of them.

### Constraints

* 1≤t≤1041 \le t \le 10^41≤t≤104
* 1≤n≤2⋅1051 \le n \le 2 \cdot 10^51≤n≤2⋅105
* n≤m≤2⋅105n \le m \le 2 \cdot 10^5n≤m≤2⋅105
* 1≤u,v≤n1 \le u, v \le n1≤u,v≤n, u≠vu \ne vu=v
* It is guaranteed that the graph is a bicycle wheel graph.
* There is at least one spoke.
* The sum of mmm over all test cases does not exceed 2⋅1052 \cdot 10^52⋅105.

### Sample 1:

Input

Output

```
4
4 4
1 2
2 3
3 1
4 1
5 6
1 2
2 3
3 4
4 1
5 1
5 3
7 12
1 2
2 3
3 4
4 5
5 6
6 1
7 1
7 2
7 3
7 4
7 5
7 6
7 9
1 2
2 3
1 3
1 4
4 5
2 6
6 5
3 7
7 5
```

```
3
3 2 1 2
2
1 2 1 2 2
3
2 3 2 3 2 3 1
3
1 2 3 2 3 1 2
```

### Explanation:

**Test case 111**: The central node is 444. ![](https://cdn-bucket-public.s3.us-east-1.amazonaws.com/download/Contest+images/ICPC2025/BICYCLE.png)

**Test case 444**: The central node is 333. ![](https://cdn-bucket-public.s3.us-east-1.amazonaws.com/download/Contest+images/ICPC2025/07.jpeg)

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[satyam\_adm](https://www.codechef.com/users/satyam_adm)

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

4
4 4
1 2
2 3
3 1
4 1
5 6
1 2
2 3
3 4
4 1
5 1
5 3
7 12
1 2
2 3
3 4
4 5
5 6
6 1
7 1
7 2
7 3
7 4
7 5
7 6
7 9
1 2
2 3
1 3
1 4
4 5
2 6
6 5
3 7
7 5

Visualize Code

RunSubmit