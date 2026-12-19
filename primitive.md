## 3. The low-degree obstruction

Locally complexify, with $z=x+iy$, $w=x-iy$, $p=u+iv$ and $q=u-iv$. Write $B,B_j$ for the continued fields, $D=\partial_z\partial_w=\Delta/4$. Then
$$
 (p\partial_z+q\partial_w)F=i B(p\partial_p-q\partial_q)F .
 \tag{1}
$$
All identities are initially local in independent $z,w$. Use a patch where $B\ne0$. If $F_0=F|_{p=q=0}$ is constant then every positive pure power coefficient vanishes by the recursions on $q=0$ and $p=0$. Subtract the constant and divide by $pq$, itself conserved. Repetition yields an integral with nonconstant scalar term, since otherwise the starting integral is a polynomial in energy on a patch and hence everywhere. The operations preserve reality.

At the linear level the coefficients of $p,q$ are $F_{0,z}/(iB),-F_{0,w}/(iB)$. Compatibility at $pq$ yields $F_{0,w}B_z-F_{0,z}B_w=0$. Define
$$
 V=\sum_j B_{j,w}/\lambda_j,\qquad V_z=B .
$$
On $q=0$ the operator after dividing by $p$ is $\partial_z-iB\partial_p$, which kills $V+p/i$. Translating the velocity variable gives $F_0=P(w,V)$ with $P$ polynomial in its second variable with analytic coefficients. Thus
$$
 P_w B_z+P_V\mathcal D=0,\qquad
 \mathcal D=V_w B_z-B B_w . \tag{2}
$$
Here $P_w$ holds the second variable fixed. Take a smaller patch where both scalar derivatives are nonzero, possible by reality and nonconstancy. Thus $n=\deg_V P\ge1$ and the leading coefficient $c(w)$ may be taken nonzero there. The swapped relation holds independently with $z,w$ exchanged, using $p=0$.
