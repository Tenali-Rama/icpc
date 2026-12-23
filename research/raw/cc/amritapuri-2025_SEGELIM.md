H - Segment Elimination Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### H - Segment Elimination

*As part of the Drone Shakti initiative, the Directorate General of Civil Aviation (DGCA) is managing a high-density "Green Zone" for autonomous delivery drones. On a specific aerial corridor, nnn drones are scheduled to pass through, each occupying a specific time segment [li​,ri​][l\_i​,r\_i​][li​​,ri​​]. To prevent mid-air collisions, two drones are considered to be in conflict if their time segments intersect. To streamline the traffic, a controller must clear the corridor by canceling at least n−2n-2n−2 drone flights. According to the safety protocol, she can clear a set of drones in a single operation only if no two drones in that set have intersecting time segments. Alisa needs to find the minimum number of operations, mmm, required to remove the necessary flights; as well as the number of subsets of at least n−2n-2n−2 drone flights that can be cleared in mmm moves.*

---

There are nnn segments on a number axis. The iii-th segment is [li,ri][l\_i, r\_i][li​,ri​]. Two segments are considered intersecting if there exists a point that is inside both segments (i.e. their intersection is non-empty).

Now, Alisa wants to remove at least n−2n - 2n−2 segments by doing the following operation multiple times:

* Select a non-empty set of segments SSS such that for any two different segments in SSS they do not intersect, then remove all segments in the set from the number axis.

Please help Alisa find out the minimum number of operations needed to remove at least n−2n - 2n−2 segments from the number axis.  
Let mmm denote this minimum number of operations. You also need to find the number of subsets sss (0≤∣s∣≤20 \le |s| \le 20≤∣s∣≤2) of intervals so that excluding sss, all the remaining intervals can be removed in mmm operations.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of multiple lines of input.
  + The first line of each test case contains a single integer nnn — the number of segments.
  + The next nnn lines describe the segments. The iii-th of these nnn lines contains two space-separated integers lil\_ili​ and rir\_iri​, denoting the segment [li,ri][l\_i, r\_i][li​,ri​].

### Output Format

For each test case, output two space-separated integers: the minimum number of operations needed and the number of subsets sss (0≤∣s∣≤20 \le |s| \le 20≤∣s∣≤2) of intervals such that excluding sss, all the remaining intervals can be removed in mmm operations.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 2≤n≤2⋅1052 \leq n \leq 2\cdot 10^52≤n≤2⋅105
* 1≤li≤ri≤2⋅n1 \le l\_i \le r\_i \le 2\cdot n1≤li​≤ri​≤2⋅n
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
6
4
1 6
1 2
6 8
2 2
2
1 2
3 4
5
2 6
5 9
2 7
6 9
8 9
2
1 2
2 4
3
3 4
3 4
3 4
4
1 2
3 4
5 6
7 8
```

```
1 2
0 1
2 5
0 1
1 3
1 11
```

### Explanation:

**Test case 111:** The minimum number of operations is 111, because we can for example remove [1,2][1, 2][1,2] and [6,8][6, 8][6,8] with one move, thus leaving two segments.  
There are also two possible subsets of intervals of size ≤2\le 2≤2 that can remain after a single move:

1. {[1,6],[2,2]}\{[1, 6], [2, 2]\}{[1,6],[2,2]}, which will remain after using the aforementioned removal of [1,2][1, 2][1,2] and [6,8][6, 8][6,8].
2. {[1,6],[1,2]}\{[1, 6], [1, 2]\}{[1,6],[1,2]}, which will remain after removing [2,2][2, 2][2,2] and [6,8][6, 8][6,8].

---

More Info

Time limit3 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[nishank\_adm](https://www.codechef.com/users/nishank_adm)

C++

​

1

Enter your code here

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

### Test against Custom Input

6
4
1 6
1 2
6 8
2 2
2
1 2
3 4
5
2 6
5 9
2 7
6 9
8 9
2
1 2
2 4
3
3 4
3 4
3 4
4
1 2
3 4
5 6
7 8

Visualize Code

RunSubmit