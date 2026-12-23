D - Empty Intersection Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### D - Empty Intersection

You are given two arrays aaa and bbb, consisting of nnn and mmm integers respectively.

You can perform the following operation any number of times (possibly zero):

* Select an element eee (e≥2e \ge 2e≥2) from either aaa or bbb.
* Remove exactly one occurrence of eee from the array from which it was taken.
* Choose two integers xxx and yyy such that min⁡(x,y)≥1\min(x, y) \ge 1min(x,y)≥1 and x+y=ex + y = ex+y=e.
* Insert xxx and yyy into the same array from which eee was chosen.

Your goal is to ensure that there doesn't exist any integer vvv which is contained in both aaa and bbb simultaneously.

Determine if it is possible to achieve this goal by performing the given operation several times (possibly, zero times).

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of three lines of input.
  + The first line of each test case contains two space-separated integers nnn and mmm — the lengths of the arrays aaa and bbb, respectively.
  + The second line contains nnn space-separated integers a1,a2,…,ana\_1, a\_2, \ldots, a\_na1​,a2​,…,an​.
  + The third line contains mmm space-separated integers b1,b2,…,bmb\_1, b\_2, \ldots, b\_mb1​,b2​,…,bm​

### Output Format

For each test case, output YES\texttt{YES}YES if it is possible to achieve the goal, and NO\texttt{NO}NO otherwise.

You can output the answer in any case (upper or lower). For example, the strings yEs\texttt{yEs}yEs, yes\texttt{yes}yes, Yes\texttt{Yes}Yes, and YES\texttt{YES}YES will be recognized as positive responses.

### Constraints

* 1≤t≤1041 \leq t \leq 10^41≤t≤104
* 1≤n,m≤2⋅1051 \le n, m \le 2 \cdot 10^51≤n,m≤2⋅105
* 1≤ai,bi≤1091 \le a\_i, b\_i \le 10^91≤ai​,bi​≤109
* The sum of nnn and the sum of mmm over all test cases each won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
3
5 6
1 2 3 4 5
6 7 8 9 10 11
1 1
1
1
2 1
5 6
5
```

```
Yes
No
Yes
```

### Explanation:

**Test case 111:** The current arrays are already valid.

**Test case 222:** No further operations can be performed. Therefore, 111 will be present in both arrays.

**Test case 333:** We can select e=5e = 5e=5 from array bbb, remove it, and insert 222 and 333. Thus, we obtain a=[5,6]a = [5, 6]a=[5,6] and b=[2,3]b = [2, 3]b=[2,3]. The intersection is empty.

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

3
5 6
1 2 3 4 5
6 7 8 9 10 11
1 1
1
1
2 1
5 6
5

Visualize Code

RunSubmit