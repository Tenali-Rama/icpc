What is this, a crossover episode Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### What is this, a crossover episode

You are given a simple polygon (that is, its edges don't intersect with each other, apart from touching at the vertices) with nnn vertices. The vertices are numbered, in clockwise order, as 1,2,…,n1, 2, \ldots, n1,2,…,n. Additionally, there are mmm non-intersecting chords within the polygon. Note however that chords can touch each other at a vertex of the polygon. A chord is defined to be a line segment connecting two vertices of the polygon and which remains completely inside the polygon.

Considering it as a graph, there will be nnn edges of the polygon, and mmm extra chords, i.e. n+mn+mn+m edges overall. Find a minimum coloring of the vertices, such that no two adjacent vertices have the same color.

### Input Format

* The first line will contain two space-separated integers, nnn and mmm, denoting the number of vertices and the number of chords respectively.
* The next mmm lines contain 222 space-separated integers, xxx and yyy, denoting a chord between vertices xxx and yyy.

It is guaranteed that there exists a simple polygon where all chords lie within the polygon and no 222 chords intersect.

### Output Format

* In the first line, print kkk, the number of colors you will be using to color the polygon's vertices.
* Then in a new line, print nnn space-separated integers, c1,c2,…,cnc\_1, c\_2, \ldots, c\_nc1​,c2​,…,cn​, where cic\_ici​ is the color of the ithi^{th}ith vertex. You should ensure that 1≤ci≤k1 \leq c\_i \leq k1≤ci​≤k.
* You should use the minimum possible number of colors. If there are multiple solutions, print any one.

### Constraints

* 3≤n≤100003 \leq n \leq 100003≤n≤10000
* 0≤m≤n−30 \leq m \leq n - 30≤m≤n−3
* 1≤x,y≤n1 \leq x, y \leq n1≤x,y≤n

### Sample 1:

Input

Output

```
4 1
1 3
```

```
3
1 2 3 2
```

### Explanation:

All adjacent node pairs are: [1, 2], [2, 3], [3, 4], [4, 1], [1, 3]. It can be seen that no two adjacent nodes have the same color, and it can be proven that we cannot do it in 222 colors.

---

More Info

Time limit1 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[evil999man](https://www.codechef.com/users/evil999man)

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

4 1
1 3

Visualize Code

RunSubmit