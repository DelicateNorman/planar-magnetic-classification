## 8. Eliminating polynomial factors

Fix a first exponent $\alpha=\pm M$ and write
$$
 b_\alpha=e^{\alpha z}\sum_{j=0}^p z^j C_j(w),\qquad C_p\ne0.
$$
Each $C_j$ is a sum of polynomial multiples of $e^{\pm Mw}$. Moreover
$$
 C_p(w)=a e^{Mw}+b e^{-Mw}
$$
with constant coefficients. Indeed at the highest $z$ degree in each exponent pair the eigenvalue equation gives $\alpha C_p'=\lambda C_p$ for that pair's contribution, with $\lambda=\alpha\beta$.

Suppose $p>0$. The common ratio relation on this ray is $b_{\alpha,w}=r_\alpha b_{\alpha,z}$. Comparing the first two powers gives
$$
 \alpha r_\alpha=C_p'/C_p,\qquad
 (C_{p-1}/C_p)'=p\, r_\alpha .
$$
These are identities of meromorphic functions after eliminating $r_\alpha$. At a zero of $C_p$ the first quotient has a nonzero residue while a derivative of a meromorphic function has zero residue. Thus $C_p$ has no zero anywhere. Both exponentials cannot occur, since $e^{2Mw}$ attains every nonzero complex value. It follows that $r_\alpha$ is constant, equal to $\pm1$.

Now the whole group depends only on $z+r_\alpha w$. It belongs to the kernel of $D^2-M^4$ since its only possible eigenvalues are $\pm M^2$. In the one variable this becomes $\partial^4-M^4$, with four simple roots. No nonconstant polynomial factor is possible, contradicting $p>0$.

Hence (4) has constant coefficients with $\alpha,\beta\in\{\pm M\}$. Reality gives
$$
 B=a e^{2Mx}+d e^{-2Mx}+b e^{2iMy}+\bar b e^{-2iMy}
$$
with $a,d$ real. Either one axis is absent, giving symmetry, or this is exactly case 2 with $k=2M$. This proves the classification in the finite exponential branch.
