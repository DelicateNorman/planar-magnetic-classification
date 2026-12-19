## 10. Exhausting local analytic germs

We adapt [2] to (5). Write $a_{\lambda,m}=g_m\lambda^{(1-m)/2}$, $f_i=T^i B_j$. Then
$$
\begin{aligned}
 \partial_z f_i&=f_{i+1},\qquad \partial_w f_i=\lambda f_{i-1},\\
 i f_i+z f_{i+1}-\lambda w f_{i-1}
          &-\sum_m m a_{\lambda,m} f_{i+m}=0 .
\end{aligned}
$$
Here $i$ is an integer index. At any point $2r$ consecutive values determine all the others, since both outer coefficients are nonzero constants and $r>1$. Thus all Taylor coefficients follow and the local solution dimension is at most $2r$.

Take the integrals
$$
 I_{\lambda,\gamma}=\int_\gamma
   \exp(zt+\lambda w/t-G_\lambda(t))\,\frac{dt}{t}.
 \tag{6}
$$
There are $r$ radial exits $\eta$ at infinity with $|\eta|=1$, $a_{\lambda,r}\eta^r>0$ real, and $r$ at zero with $a_{\lambda,-r}\eta^{-r}>0$ real. Start at 1 and follow a unit arc and then the chosen radius. The integrals converge normally for bounded $z,w$ even with fixed Laurent insertions. Endpoint terms at 1 cancel in differences. The $2r-1$ differences from one reference exit and one positively oriented unit circle solve (5) by integrating a total derivative. The circle is nonzero as a function, since the pure derivatives of both kinds at zero read all Laurent coefficients of $e^{-G_\lambda}$ up to nonzero factors.

For a single mode, the ray estimates in §§12–13 isolate each infinity exit; exchanging $z,w$ isolates each zero exit. Hence a zero linear combination has no open-path coefficients, then no circle coefficient. Independence of entire functions gives independence at every germ. Thus the dimension bound is attained and the representation is exhaustive. This uses no growth bound on the given local data.
