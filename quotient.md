## 11. A quotient obstruction using leading terms only

Combine paths into a sum of single exits with coefficients summing to zero for each mode, plus circles. Only the fields and their derivatives are continued; the original integral need not be entire. Fix $w$ in the patch of §3. Equation (2) is then entire in $z$ and persists by the identity theorem.

On an eventual ray where the following quotients exist, let
$$
 A=V_w/B,\qquad K=V B_z/B^2.
$$
This local use of $A$ is independent of the Euler operator in §4. Since $V_z=B$, equation (2) gives exactly
$$
 A_z=-\mathcal D/B^2
     =\frac{P_w(w,V)}{V P_V(w,V)}K .
 \tag{7}
$$
Suppose $|V|$ grows faster than every power, $K\to1$, and $A=o(|z|)$. Then $A_z\to c'(w)/(n c(w))$. A nonzero limit would give linear growth by integrating along the ray. Thus $c'(w)=0$, and now $A_z=O(1/|V|)$. Integration again implies that $A$ has a finite limit approached faster than every inverse power.

We will exhibit either a nonzero inverse power equivalent for $A$ with limit zero, or sublinear unbounded growth. Both contradict (7). This method, from [3], does not differentiate asymptotic formulas. In (6), $B_z$ inserts $t$ and the chosen primitive $V$ inserts $1/t$. The factor for $V_w$ is $\lambda/t^2$. In particular if several exponents give the same dominant phase, their factors for $V_w$ can have **different signs or complex phases**. It is not sufficient simply to keep a mode of largest modulus.
