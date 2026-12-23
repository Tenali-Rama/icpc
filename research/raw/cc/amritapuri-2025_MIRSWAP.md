D - Point Mirror Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### D - Point Mirror

*Under the Make in India initiative, a team of engineers is calibrating an automated assembly line. The system consists of nnn high-precision robotic grippers positioned along a linear track. Initially, each gripper is located at a specific coordinate​. To fine-tune the assembly process, the control software can execute two types of maneuvers: it can swap the positions of any two grippers to reorganize the sequence, or it can mirror one gripper across another to reach new calibration points. The engineering team has a target configuration where each gripper has a designated final position​. Your task is to determine if the robotic system can reach this exact target state using any number of these two fundamental maneuvers.*

---

There are nnn points on a number line. Initially, the iii-th point is at coordinate aia\_iai​.

You can perform the following operations any number of times, in any order:

* **Operation 111**: Choose two distinct points iii, jjj and swap them.
* **Operation 222**: Choose two distinct points iii, jjj and mirror point iii across point jjj.  
  Formally, set ai:=2aj−aia\_i := 2a\_j - a\_iai​:=2aj​−ai​

Is it possible to have the iii-th point be at bib\_ibi​ after all operations for all iii (1≤i≤n)(1 \le i \le n)(1≤i≤n)?

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of multiple lines of input.
  + The first line of each test case contains a single integer nnn — the number of points.
  + The next nnn lines describe the points. The iii-th of these nnn lines contains two space-separated integers aia\_iai​ and bib\_ibi​, denoting the initial coordinate and desired final coordinate of point iii.

### Output Format

For each test case, output the answer — YES\tt{YES}YES if it is possible to reach the desired final state after all operations, and NO\tt{NO}NO otherwise.

You can output the answer in any case (upper or lower). For example, the strings Yes\texttt{Yes}Yes, yes\texttt{yes}yes, yEs\texttt{yEs}yEs, and YES\texttt{YES}YES will all be recognized as valid responses for cases where reaching the final configuration is possible.

### Constraints

* 1≤t≤1041 \leq t \leq 10^41≤t≤104
* 1≤n≤2⋅1051 \leq n \leq 2\cdot 10^51≤n≤2⋅105
* −109≤ai,bi≤109-10^9 \leq a\_i, b\_i \leq 10^9−109≤ai​,bi​≤109
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
6
1
1 1
1
0 2
2
0 3
1 2
2
1 5
2 7
3
-3 5
9 13
7 5
3
-3 11
9 25
7 9
```

```
YES
NO
YES
NO
NO
YES
```

### Explanation:

**Test case 111:** The only point is already at the desired coordinate.

**Test case 333:** The following sequence of operations achieves the desired coordinates.

1. The initial coordinates are [0,1][0, 1][0,1].
2. Mirror point 111 across point 222. The coordinates are now [2,1][2, 1][2,1].
3. Swap point 111 with point 222. The coordinates are now [1,2][1, 2][1,2].
4. Mirror point 111 across point 222. The coordinates are now [3,2][3, 2][3,2]. These are the desired coordinates.

**Test case 666:** The following sequence of operations achieves the desired coordinates.

1. The initial coordinates are [−3,9,7][-3, 9, 7][−3,9,7].
2. Swap point 222 with point 333. The coordinates are now [−3,7,9][-3, 7, 9][−3,7,9].
3. Mirror point 222 across point 333. The coordinates are now [−3,11,9][-3, 11, 9][−3,11,9].
4. Mirror point 111 across point 222. The coordinates are now [25,11,9][25, 11, 9][25,11,9].
5. Swap point 111 with point 222. The coordinates are now [11,25,9][11, 25, 9][11,25,9]. These are the desired coordinates.

For test cases 2,4,52, 4, 52,4,5 it can be proven that it is impossible to have the points at the desired coordinates.

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[nishank\_adm](https://www.codechef.com/users/nishank_adm)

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

6
1
1 1
1
0 2
2
0 3
1 2
2
1 5
2 7
3
-3 5
9 13
7 5
3
-3 11
9 25
7 9

Visualize Code

RunSubmit