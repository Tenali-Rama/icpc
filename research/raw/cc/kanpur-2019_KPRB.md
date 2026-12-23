K-Prob Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### K-Prob

You are given a string SSS of length nnn and an integer KKK.  
We will define F(L)F(L)F(L) here. Let's choose KKK random sub-strings of length LLL from SSS.  
Then F(L)F(L)F(L) equals the probability such that all of them are pairwise identical.

See the **Explanation** section for more clarity.

You have to find F(L)F(L)F(L) for each 1≤L≤n1 \leq L \leq n1≤L≤n.

It can be shown that any F(L)F(L)F(L) can be expressed as a fraction PQ\frac{P}{Q}QP​, where PPP and QQQ are coprime integers, P≥0P \geq 0P≥0, Q>0Q > 0Q>0 and QQQ is coprime with 998244353998244353998244353. You should compute P×Q−1mod  998244353P \times Q^{-1} \mod 998244353P×Q−1mod998244353, where Q−1Q^{−1}Q−1 denotes the multiplicative inverse of QQQ modulo 998244353998244353998244353.

### Input Format

* First line will contain two integers, nnn (the length of string SSS) and KKK.
* Next line will contain the string SSS.

### Output Format

Print nnn space separated integers, F(L)F(L)F(L), for each 1≤L≤n1 \leq L \leq n1≤L≤n, in a single line.

### Constraints

* 1≤n≤1061 \leq n \leq 10^61≤n≤106
* 2≤K≤1062 \leq K \leq 10^62≤K≤106
* It’s guaranteed that SSS contains only lower-case Latin letters.

### Sample 1:

Input

Output

```
5 3
ababa
```

```
239578645 748683265 332748118 748683265 1
```

### Explanation:

In our sample, for L=3L= 3L=3, we have 3 sub-strings:

* abaabaaba (Starting from 1st position)
* babbabbab (Starting from 2nd position)
* abaabaaba (Starting from 3rd position)

Among them we can choose in the following ways, to get all 3 of them pairwise identical:

* (1,1,1):Probability = 13×13×13=127(1, 1, 1) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(1,1,1):Probability = 31​×31​×31​=271​
* (2,2,2):Probability = 13×13×13=127(2, 2, 2) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(2,2,2):Probability = 31​×31​×31​=271​
* (3,3,3):Probability = 13×13×13=127(3, 3, 3) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(3,3,3):Probability = 31​×31​×31​=271​
* (1,1,3):Probability = 13×13×13=127(1, 1, 3) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(1,1,3):Probability = 31​×31​×31​=271​
* (1,3,1):Probability = 13×13×13=127(1, 3, 1) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(1,3,1):Probability = 31​×31​×31​=271​
* (3,1,1):Probability = 13×13×13=127(3, 1, 1) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(3,1,1):Probability = 31​×31​×31​=271​
* (3,3,1):Probability = 13×13×13=127(3, 3, 1) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(3,3,1):Probability = 31​×31​×31​=271​
* (3,1,3):Probability = 13×13×13=127(3, 1, 3) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(3,1,3):Probability = 31​×31​×31​=271​
* (1,3,3):Probability = 13×13×13=127(1, 3, 3) : Probability\ =\ \frac{1}{3} \times \frac{1}{3} \times \frac{1}{3} = \frac{1}{27}(1,3,3):Probability = 31​×31​×31​=271​

(1,3,3)(1, 3, 3)(1,3,3) means that the three random substrings chosen are the substring starting at index 1, at index 3 and at index 3.

So F(3)=9×127=13F(3) = 9 \times \frac{1}{27} = \frac{1}{3}F(3)=9×271​=31​

---

More Info

Time limit4 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[msi\_cse\_buet](https://www.codechef.com/users/msi_cse_buet)

C++

​

1

Enter your code here

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

### Test against Custom Input

5 3
ababa

Visualize Code

RunSubmit