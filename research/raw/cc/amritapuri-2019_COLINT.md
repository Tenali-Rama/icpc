Coloring Intervals Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:2050

Expand

[Prev](/problems/null)[Next](/problems/CUTSQRS)

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Coloring Intervals

You are given nnn intervals on the XXX axis. Each interval iii is specified by its ends [Li,Ri][L\_i, R\_i][Li​,Ri​]. You want to color each interval either blue or yellow. After coloring all the intervals, the XXX axis will have 444 colors:

* **White**, the part of XXX axis contained in no interval.
* **Blue**, the part of XXX axis contained in at least one blue colored interval and no yellow colored interval.
* **Yellow**, the part of XXX axis contained in at least one yellow colored interval and no blue colored interval.
* **Green**, the part of XXX axis contained in at least one blue colored interval and at least one yellow colored interval.

You want to color the intervals so that the total length of the part colored green is maximized. If there are multiple ways to color which maximize the green part, you can output any of them.

### Input Format

* First line will contain TTT, number of testcases. Then the testcases follow.
* The first line of each testcase contains nnn, the number of intervals.
* The ithi^{\text{th}}ith of the next nnn lines contains two integers LiL\_iLi​ and RiR\_iRi​ describing the ithi^{\text{th}}ith interval.

### Output Format

For each testcase, output a single string on a new line, whose ithi^{\text{th}}ith character is 000 if you color the ithi^{\text{th}}ith interval blue, and 111 if you color it yellow.

### Constraints

* 1≤T≤1051 \leq T \leq 10^51≤T≤105
* 1≤n≤1051 \leq n \leq 10^51≤n≤105
* The sum of nnn over all testcases doesn't exceed 10510^5105.
* 1≤Li≤Ri≤1091 \leq L\_i \leq R\_i \leq 10^91≤Li​≤Ri​≤109 for all 1≤i≤n1 \leq i \leq n1≤i≤n.

### Sample 1:

Input

Output

```
1
3
3 7
2 5
6 9
```

```
100
```

### Explanation:

The intervals are [3,7][3, 7][3,7], [2,5][2, 5][2,5], [6,9][6, 9][6,9]. It is optimal to color them in yellow, blue and blue respectively. In this coloring:

* [2,3)∪(7,9][2, 3) \cup (7, 9][2,3)∪(7,9] is colored blue.
* (5,6)(5, 6)(5,6) is colored yellow.
* [3,5]∪[6,7][3, 5] \cup [6, 7][3,5]∪[6,7] is colored green, with a total length of (5−3)+(7−6)=3(5 - 3) + (7 - 6) = 3(5−3)+(7−6)=3.
* Rest of the XXX axis is colored white.

Please note that colors at the endpoints of the intervals don't matter when computing the lengths, and we can ignore them. Open and closed intervals have been used in the explanation section only for clarity, and it doesn't matter whether they are open or closed.

Note that `011` is also a valid output.

---

More Info

Time limit1 secs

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

1
3
3 7
2 5
6 9

Visualize Code

RunSubmit