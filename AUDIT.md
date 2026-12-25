# Proof audit

The references below use the numbering in the [manuscript](output/pdf/paper.pdf). This document records the internal mathematical checks and additional details. It does not represent a referee report.

## 1. The Green function

* Loewner fixes the planar logarithmic coefficient on p. 419 and gives the expansion in Lemma 3 on p. 426. In the inverted domain the singularity is $\rho^2\log\rho$. The identity $\Delta(\rho^2\log\rho)=4\log\rho+4$ and flux $2\pi$ for $\log\rho$ give the source $8\pi\delta_0$. The term $a|x|^2$ at infinity belongs to the regular part under inversion. Requiring decay at infinity would change the problem.
* Inversion is used only with an origin strictly inside the body. The image domain need only be bounded and contain the origin. No convexity of that image is assumed. For smooth bodies the clamped traces give exactly the homogeneous Dirichlet conditions for the fourth-order operator. At the pole the cutoff subtraction works even when point evaluation on $H^2_0$ is unbounded.
* For $d=3,4,d\ge5$ respectively the source coefficients are $8\pi$, $4|S^3|$ and $2(d-4)(d-2)|S^{d-1}|$. Only for $d=2,3$ is the full inverted solution tested against itself. In higher dimensions the coercive problem is for the regular correction alone.
* Changing the inversion center gives the same normalization. Indeed, in coordinates $y=I(x)$ a translation by $a$ in the $x$ chart gives the smooth transition $Y=(y-a|y|^2)/D$, $D=1-2a\cdot y+|a|^2|y|^2$, and $|Y|=|y|/\sqrt D$. The transition for the regular term multiplies by $D^{(4-d)/2}$. The singular terms therefore agree modulo smooth functions, also in the logarithmic cases. The difference is smooth at the pole and biharmonic, with zero clamped data, hence zero by the energy identity.

## 2. Why no maximum principle for the plate is needed

The second-order maximum principle is applied to $h$ and $V_n$ only. Their behavior at infinity matters. In dimension two Kelvin inversion removes a bounded harmonic singularity. In dimension three the leading directional terms $2a(n\cdot x)/|x|$ cancel in $V_n$. In higher dimensions each summand tends to zero. For $d\ge3$ an exhaustion with outer boundary values converging uniformly to zero suffices.

If $h$ vanished identically outside, the extension of $\Gamma$ by zero would be harmonic distributionally on the entire space. The local $H^2$ extension means its distributional Laplacian is an $L^2_{\rm loc}$ function, so a boundary of measure zero cannot carry a residual term. Unique continuation from the interior contradicts the nonzero far-field behavior.

## 3. The sign and the constant case

The same unit vector $n$ is used in the support function, the directional derivative and the Hopf lemma. It points out of the body and into the equation domain. Hold it fixed when differentiating.

For all tangent vectors $\tau$, differentiating the clamped gradient along the boundary gives $D^2\Gamma\,\tau=0$. The Hessian is symmetric and its only possible nonzero eigenvalue is $h$. At a support point $m=0$, while $\partial_n m=1$. These give $\partial_n V_n=h-2h=-h$. At a zero of $h$ this contradicts Hopf's strictly negative derivative for a nonconstant harmonic function attaining a maximum.

If $V_n$ is constant, its contact value makes it zero. On the rest of the boundary $m<0$ forces $h=0$. At every point on the contact face the same normal is valid and the derivative identity forces $h=0$ there too. Since $h$ has zero boundary data and the behavior at infinity described above, $h$ would vanish everywhere. No curvature lower bound or strict convexity is used.

## 4. Dependence on the shape

A smooth convex body containing a ball around zero has smooth positive radial function. Its gauge is convex, and the gauge interpolation preserves convexity. Under inversion the interpolated gauge on the sphere is itself the new radius. The cutoff and its support are fixed along the entire path.

Under the radial diffeomorphisms the clamped domains of the operators are fixed. [Gazzola, Grunau and Sweers, Corollary 2.21](https://www.mi.uni-koeln.de/~gsweers/pdf/GGS.pdf#page=60) applies with order four, zero lower-order coefficients and smooth boundary. Its uniqueness hypothesis follows by energy. The conjugated coefficients converge in the uniform norm, so the operators converge from $W^{4,p}\cap W^{2,p}_0$ to $L^p$. Invert locally and use $p>d$. The polar cutoff removes the coordinate singularity at the center. In particular the minimum on the moving boundary is continuous.

For arbitrary bodies the outer approximants yield inner inverted domains. Density of test functions proves convergence of the projections in the energy norm without nested domains. Local elliptic estimates upgrade convergence to all derivatives on exterior compact sets. Weak inequalities suffice at this stage. Strong positivity of $h$ and the positive derivative on each outward ray imply strict positivity by comparing two distinct exterior points.

In dimension two the final trace argument uses uniform density of $K$ at its boundary. If $B_a(0)\subset K\subset B_b(0)$ then the homothety of $B_a(0)$ about a point $p\in\partial K$ by the factor $\delta/(a+b)$ lies in $K\cap B_{2\delta}(p)$. Poincaré with a fixed fraction of the ball as zero set follows by subtracting the mean and estimating that mean on the zero set. Applying it to the function and its first derivatives proves Section 4.3, including the existence of a zero derivative at corners.

## 5. Capacity

The admissible set is the Hilbert closure of tests **equal to one near the set**. The proof does not replace this by a unilateral inequality. For the exterior function in $d\ge5$, $U=1-\Gamma$ satisfies $|D^j U|=O(r^{4-d-j})$ through order two. Thus on a cutoff annulus the squared energy of the error is $O(R^d R^{4-2d})=O(R^{4-d})$, and the remaining tail has the same bound. Density of clamped variations and orthogonality identify the minimizer.

Lower-dimensional compact convex sets are treated directly in the energy space by outer approximation. No inversion center in such a set is required. If the harmonic function $-\Delta U_F$ vanished identically outside, the energy would vanish since $\Delta U_F=0$ almost everywhere on $F$. Positive capacity rules this out. The gradient inclusion then forbids a plateau anywhere outside $F$.

## 6. Computation

[verify.py](verify.py) checks Kelvin covariance via the commuting radial Euler and spherical Laplace operators. It checks the auxiliary identity on three-variable monomials of degree at most four, the contact derivative algebra, and the ball and ellipse formulas with symbolic parameters. The algebra checks provide no substitute for elliptic regularity, the maximum principle, the Hopf lemma or the limiting arguments.
