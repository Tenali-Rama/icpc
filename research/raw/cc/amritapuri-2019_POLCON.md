Polygon Containment Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Polygon Containment

Bob has created NNN convex polygons on a 2−D2-D2−D plane, which are numbered from 111 to NNN. He wants Alice to pick a maximum subset of these polygons such that no two polygons, i,ji, ji,j (i≠j)(i \ne j)(i=j), chosen in the subset are such that the ithi^{th}ith polygon is contained strictly within the jthj^{th}jth polygon or vice-versa.

Help Alice find the size of the maximum subset.

**Note:**

* By maximum subset, we mean a subset containing the maximum number of polygons.
* A convex polygon AAA is said to be strictly inside another convex polygon BBB if none of its vertices lie on an edge of BBB or outside BBB.

### Input Format

* The first line of the input contains a single integer TTT denoting the number of test cases. The description of TTT test cases follows.
* The first line of each test case contains a single integer NNN, the number of polygons. The description of each polygon follows.
* The ithi^{th}ith polygon is described as follows:
  + The first line contains an integer denoting the number of vertices of the polygon, ViV\_iVi​.
  + ViV\_iVi​ lines follow. Each line contains 222 space-separated integers denoting the xxx co-ordinate and yyy co-ordinate of that vertex respectively.
  + The vertices are ordered in anti-clockwise direction.

### Output Format

For each test case, print a single line containing an integer - the size of the largest subset of polygons that can be chosen as per the requirements mentioned in the problem.

### Constraints

* 1≤T≤51 \le T \le 51≤T≤5
* 2≤N≤1002 \le N \le 1002≤N≤100, where NNN denotes the number of polygons
* 3≤Vi≤1003 \le V\_i \le 1003≤Vi​≤100, where ViV\_iVi​ denotes the number of vertices in the ithi^{th}ith polygon.
* −109≤-10^9 \le−109≤ all coordinates of vertices ≤109\le 10^9≤109
* Sum of NNN across all TTT testcases does not exceed 100100100.

### Sample 1:

Input

Output

```
3
2
4
0 0
1 0
1 1
0 1
4
2 0
3 0
3 1
2 1
3
10
56 0
85 14
93 24
97 33
99 52
96 69
91 78
6 75
4 71
0 59
5
50 42
74 33
77 36
76 55
56 57
30
110 147
111 142
112 139
114 134
117 129
122 123
126 119
132 115
136 113
141 111
146 110
163 110
181 118
184 120
189 125
194 132
195 134
199 145
198 167
192 180
183 190
178 193
167 198
161 199
142 198
137 196
124 188
117 180
113 173
110 164
2
4
0 2
0 0
2 0
2 2
4
0 2
0 1
1 1
1 2
```

```
2
2
2
```

### Explanation:

**Example case 1:** Polygon 111 is not contained inside Polygon 222 and neither is Polygon 222 contained in Polygon 111. Hence, both of them can be selected in the optimal solution.

**Example case 2:** Polygon 222 lies inside Polygon 111. Hence, at most one of them can be selected in the subset.

![](https://CodeChef.com/uploads/2019/AR/2.jpeg)

**Example case 3:** Polygon 222 has a vertex lying on a side of Polygon 111 and hence, it is not strictly inside Polygon 111. Both polygons can be selected in the optimal solution.

---

More Info

Time limit1 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[wittyceaser](https://www.codechef.com/users/wittyceaser)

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

3
2
4
0 0
1 0
1 1
0 1
4
2 0
3 0
3 1
2 1
3
10
56 0
85 14
93 24
97 33
99 52
96 69
91 78
6 75
4 71
0 59
5
50 42
74 33
77 36
76 55
56 57
30
110 147
111 142
112 139
114 134
117 129
122 123
126 119
132 115
136 113
141 111
146 110
163 110
181 118
184 120
189 125
194 132
195 134
199 145
198 167
192 180
183 190
178 193
167 198
161 199
142 198
137 196
124 188
117 180
113 173
110 164
2
4
0 2
0 0
2 0
2 2
4
0 2
0 1
1 1
1 2

Visualize Code

RunSubmit