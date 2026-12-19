## 18. Independent checks

The proof does not use a numerical estimate. The accompanying symbolic program verifies the Lie derivative in §2, nontrivial angular dependence and rejection of three altered cases. It also checks the two signs in the Laurent substitutions for $p^h q^{1-h}$ and the two support inequalities of §7 on all nonempty subset pairs from $\{1,\ldots,7\}$. Only matched singleton supports survive there.

**Tied exits.** For $r=9$, $g_9=g_{-9}=1$ with all other coefficients zero, take $\lambda$ over the fourth roots of unity. Then
$$
 G_\lambda(t)=t^9+\lambda t^{-9}.
$$
Each growing polynomial equals $t^9$. For ray coefficients $\lambda^j$ the combined amplitude in $s=1/t$ is
$$
 H_j=\sum_{\lambda^4=1}\lambda^j e^{\lambda(ws-s^9)} .
$$
At $j=1$ the first surviving term is $4 w^3 s^3/6$, giving $A\sim3s_*/w$. At $j=0$ the constant survives but its derivative vanishes, giving $A\sim w^3s_*^5/6$. These test different orders in both numerator and denominator. The script checks all four characters.

**Tied circles.** At $r=7$ use $g_7=g_{-7}=-1$ and the same four eigenvalues. Then $G_\lambda(t)=-\lambda t^7-t^{-7}$. At $w=2$ with a positive observation ray the winning mode is $\lambda=1$: the $w/t$ term breaks the tie. Here $A\sim1/l^2$.

The independent quadrature integrates scaled neighborhoods at successively larger parameters, with cancellations taken before division. The three predicted ratios approach one; see the accompanying diagnostic notes. The tied examples test the comparison of individual contour terms, not the existence of real integrable fields built from those terms.
