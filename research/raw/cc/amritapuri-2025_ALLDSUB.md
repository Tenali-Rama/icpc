J - Varied Subsequences Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### J - Varied Subsequences

*With the success of the NavIC navigation system, ISRO is working on a new constellation of small satellites launched via the SSLV (Small Satellite Launch Vehicle). To prevent signal collisions, each satellite in a cluster must operate at a distinct relative power level compared to a central ground station frequency x. If the absolute power offsets are not unique, the signals will suffer from destructive interference. During a telemetry scan, the ground station receives an array of power levels. You are tasked with identifying a subsequence of these levels that cannot be made distinct through any reference frequency x, signaling a potential communication bottleneck in the satellite network.*

---

An array bbb of length mmm is said to be *varied* if there exists an integer xxx satisfying the following:

* Let ccc be an array of length mmm such that ci=∣bi−x∣c\_i = |b\_i - x|ci​=∣bi​−x∣.
* Then, it must hold that ci≠cjc\_i \neq c\_jci​=cj​ for 1≤i<j≤m1 \le i \lt j \le m1≤i<j≤m, i.e. all the elements of ccc are distinct.

In particular, an array of length 111 is always *varied*.

Here, ∣y∣|y|∣y∣ denotes the absolute value of yyy. For example, ∣1∣=1,∣−2∣=2,∣0∣=0|1| = 1, |-2| = 2, |0| = 0∣1∣=1,∣−2∣=2,∣0∣=0.

---

You're given an array aaa of length nnn.  
Your task is to find any non-empty subsequence†^\dagger† of aaa that's **not** *varied*.

If multiple such subsequences exist, you may find any of them.  
If no such subsequence exists, print −1-1−1.

†^\dagger† A subsequence is a sequence that can be derived from the given sequence by deleting zero or more elements without changing the order of the remaining elements.  
For example, [1,2,2][1, 2, 2][1,2,2] and [3,2][3, 2][3,2] are subsequences of [1,2,3,2][1, 2, 3, 2][1,2,3,2], but [3,1][3, 1][3,1] and [1,1,2][1, 1, 2][1,1,2] are not.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of two lines of input.
  + The first line of each test case contains a single integer nnn — the length of the array.
  + The second line contains nnn space-separated integers a1,…,ana\_1, \ldots, a\_na1​,…,an​

### Output Format

For each test case,

* If there does not exist a subsequence of the given that's **not** *varied*, print one line containing the integer −1-1−1.
* Otherwise, print two lines.
  + The first line should contain an integer kkk (1≤k≤n1 \le k \le n1≤k≤n), denoting the size of the subsequence you found.
  + The second line should contain kkk space-separated integers denoting the elements of the subsequence, in order from left to right.

If there are multiple possible subsequences that are **not** *varied*, you may print any of them.

### Constraints

* 1≤t≤10001 \leq t \leq 10001≤t≤1000
* 1≤n≤20001 \leq n \leq 20001≤n≤2000
* 1≤ai≤1091 \le a\_i \le 10^91≤ai​≤109
* The sum of nnn over all test cases won't exceed 200020002000.

### Sample 1:

Input

Output

```
2
4
8 9 5 8
2
10 20
```

```
3
8 9 8
-1
```

### Explanation:

**Test case 111:** [8,9,8][8, 9, 8][8,9,8] is a subsequence of a=[8,9,5,8]a = [8, 9, 5, 8]a=[8,9,5,8], and it can be proved that it is not *varied*.

**Test case 222:** The three subsequences of the array are [10],[20],[10,20][10], [20], [10, 20][10],[20],[10,20]. It can be proved that they're all *varied*, so no solution exists.

---

More Info

Time limit1 secs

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

2
4
8 9 5 8
2
10 20

Visualize Code

RunSubmit