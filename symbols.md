## 4. The high-degree obstruction

As in [1,2], subtract constant energy powers to make the leading velocity term $T$ of degree $N$ nonradial. A radial coefficient at this degree must be constant by (1). With
$$
 L=zq-wp,\quad R=p\partial_p-q\partial_q,\quad
 J=z\partial_z-w\partial_w,\quad A=z\partial_z+w\partial_w,
$$
the free transport equation for $T$ gives
$$
 T=\sum_{a=0}^N L^a P_a(p,q),
$$
with constant homogeneous $P_a$ of degree $N-a$. Indeed at any center each homogeneous position term over rational velocities is a multiple of the corresponding power of centered $L$. The scalar factor must be polynomial by coprimality of the two extreme coefficients, so the expansion terminates. Translate back.

Use $Q^*=Q(\partial_w,-\partial_z)$. For each mode and each $a$ one has
$$
 (R P_a)^*B_j+(a+1)P_{a+1}^*J B_j=0,\qquad P_{N+1}=0 .
 \tag{3}
$$
For clarity, the degree-$N$ transport compatibility test replaces a velocity monomial $p^kq^l$ by the corresponding derivatives of its coefficient as in $Q^*$. The transport side cancels. The other side is the sum of the displayed brackets acted on by $(-1)^a(A+N+1)^{\underline a}$, falling factorial. To check this expand $L^a p^kq^l$ against $z^i w^j$. The extra factor after the common sign and derivatives is
$$
 (k-l)(i+j+2)_a-a(i-j)(i+j+3)_{a-1},
$$
with rising factorials and second term absent at $a=0$. This follows from binomial convolution with weight $k-l+2h-a$ on the term containing $h$ copies of $-wp$. The second contribution belongs to the preceding bracket.
