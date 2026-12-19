## 13. Separating lower powers at infinity

Write $P_j(t)$ for the positive powers of $G_{\lambda_j}(t)$ and $Q_j(1/t)$ for the negative powers. Among the tied leading coefficients of §12 include in the phase **all** positive powers:
$$
 S_j(u)=\Lambda e^{i\theta}u-P_j(\eta l u).
$$
The scaled functions $S_j/\Lambda$ converge with derivatives near $u_*$ to $\phi_\theta$. Each has a unique nearby saddle $u_j=u_*+o(1)$ by the simple-root theorem.

If two polynomials differ, let $d_0<r$ be the highest differing power and let $c$ be the coefficient there of $P_i-P_j$. Then
$$
 S_i(u_i)-S_j(u_j)=-c(\eta l u_*)^{d_0}+o(l^{d_0}).
 \tag{8}
$$
Indeed the derivative difference after scaling is $O(l^{d_0}/\Lambda)$, so the saddle displacement is of that order by uniform local invertibility. Its effect on the critical value of one phase is quadratic, $O(l^{2d_0}/\Lambda)=o(l^{d_0})$. Evaluate the difference of phases at the other saddle to obtain (8). A single sufficiently small $\theta$ makes the real leading coefficient nonzero for every differing pair, since $d_0>0$. This separates distinct polynomials by more than any logarithmic power cost in the exponent.

For a fixed group sharing $P$, the actual saddle of this polynomial phase is common. Inserting a factor $C t^m(1+O(1/t))$ analytic near infinity with $C\ne0$ and fixed integer $m$ gives a leading term
$$
 \frac{e^{S(u_P)}}{\sqrt\Lambda}\,C(\eta l u_*)^m(K_\theta+o(1)),
 \qquad K_\theta\ne0 .
$$
Rescale the horizontal displacement by $\sqrt\Lambda$. The normalized differential tends to $dv/u_*$, and the limit integral has factor $\exp(\phi_\theta''(u_*)v^2/2)$ with strictly negative real quadratic part. Gaussian domination from §12 proves the formula, with the same $K_\theta$ for all such insertions.
