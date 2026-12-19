## 14. When the entire growing phase agrees

For all modes in one group with the same $P$ and exit $\eta$, use their common outgoing tail. Any differences in connecting arcs were already bounded. With $s=1/t$ the combined amplitude is
$$
 H(s,w)=\sum_{j\in I} c_j\exp(\lambda_j w s-Q_j(s)).
$$
Here $c_j$ are the nonzero path coefficients. Both $H$ and $H_w$ are analytic near $s=0$ and neither vanishes identically as a function of $(s,w)$. For every fixed small $s\ne0$, the exponentials in $w$ have distinct rates, and differentiating multiplies the coefficients by nonzero numbers. Equivalently the relevant Vandermonde matrices are invertible.

Use the first Taylor coefficients not identically zero in $w$ to write
$$
 H=s^m(h(w)+O(s)),\qquad H_w=s^p(k(w)+O(s)),\qquad p\ge m\ge0.
$$
The last inequality holds because differentiation in $w$ cannot lower the order of a series whose lower coefficients vanish identically. Choose one fixed $w$ in the original coefficient patch avoiding the zeros of all these finitely many leading coefficients and of $c(w)$ in §3.

The four amplitudes for $B,B_z,V,V_w$ are $H,tH,H/t,H_w/t$, respectively. Thus even if leading terms cancel within a group, their losses are at most polynomial. By (8) a single group dominates all four integrals. On writing $s_*=(\eta l u_*)^{-1}$, the preceding Gaussian formula gives
$$
 B_z/B\sim 1/s_*,\qquad V/B\sim s_*,\qquad
 A=V_w/B\sim(k(w)/h(w))s_*^{1+p-m}.
$$
The real part of the winning critical value is bounded below by a positive multiple of $\Lambda$. Hence $B,V$ grow superpolynomially, $K\to1$, and $A$ decays as a genuine power. This contradicts §11.
