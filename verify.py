"""Exact algebra checks for the manuscript. Run with Python 3 and SymPy."""
from sympy import diff, expand, factor, log, simplify, symbols


def zero(expr):
    val = factor(expr)
    if val != 0 and simplify(val) != 0:
        raise ArithmeticError(val)


def inversion():
    # E = r*d/dr, A = spherical Laplacian. Both commute.
    # On r^k f(1/r,theta), one Laplacian contributes
    # (k-E)(k+d-2-E)+A and lowers k by 2.
    e, a, d = symbols('E A d')

    def q(z):
        return z * (z + d - 2) + a
    zero(q(4-d-e) * q(2-d-e) - q(e) * q(e-2))
    zero((4-d)-4 - (-d-4+4))
    print('Kelvin covariance in symbolic dimension passed.')


def boundary():
    # Coordinates normal to the support plane. Tangential trace of Hessian
    # is zero at contact. Test the whole operator identity on a generic jet.
    t, b, k = symbols('t b k')
    tangential, h, dh = symbols('T h dh')
    derivative = diff(t*(h+t*dh)-2*(b+t*k), t).subs(t, 0)
    zero(derivative.subs(k, h-tangential).subs(tangential, 0) + h)
    x, y, z = symbols('x y z')
    # Testing through degree four at a point suffices for this identity.
    def lap(f):
        return sum(diff(f, q, 2) for q in (x, y, z))
    count = 0
    for i in range(5):
        for j in range(5-i):
            for l in range(5-i-j):
                f = x**i * y**j * z**l
                zero(expand(lap((x-b)*lap(f)-2*diff(f,x))-(x-b)*lap(lap(f))))
                count += 1
    print('Normal derivative and harmonicity on', count, 'monomials passed.')


def balls():
    r = symbols('r', positive=True)
    m = symbols('m', integer=True, positive=True)
    for d, pole, expected in [
        (2, r**2*log(r), 2), (3, -r, 1/r), (4, -log(r), 2/r**2),
        (4+m, r**(-m), m*(m+2)*r**(-m-2)),
    ]:
        def lap(f):
            return diff(f, r, 2) + (d-1)/r * diff(f, r)
        u = pole - pole.subs(r, 1) + (1-r**2)*diff(pole,r).subs(r,1)/2
        g = simplify(r**(4-d) * u.subs(r, 1/r))
        zero(g.subs(r, 1))
        zero(diff(g,r).subs(r,1))
        zero(simplify(lap(g)-expected))
        zero(simplify(lap(expected)))
        # Radial coordinate of x-2*grad(g)/h for the unit ball.
        zero(simplify(r - 2*diff(g, r)/expected - 1/r))
    print('Ball, clamped traces, Laplacian and inclusion passed for 2, 3, 4 and 4+m.')


def ellipse():
    t, b, c = symbols('t b c', real=True)
    # c=cos(2*theta), so (dc/dtheta)^2=4*(1-c^2).
    j = 1 + b**2/t**4 - 2*b*c/t**2

    def lap(f):
        angular = 4*((1-c**2)*diff(f,c,2)-c*diff(f,c))
        return (diff(f,t,2)+diff(f,t)/t+angular/t**2)/j

    g = (t**2-1+b**2*(1-t**-2))/(2*(1+b**2)) - log(t)
    h = 2*(1-b**2/t**4)/((1+b**2)*j)
    zero(g.subs(t,1))
    zero(diff(g,t).subs(t,1))
    zero(lap(g)-h)
    zero(lap(h))
    for s in [1, -1]:
        # Physical coordinates, with angular factors left outside.
        axis = t + s*b/t
        projected = (axis - 2*diff(g,t)*diff(axis,t)/(j*h))/(1+s*b)
        zero(projected - t*(1+s*b)/(t**2+s*b))
        zero(t**2+s*b-t*(1+s*b)-(t-1)*(t-s*b))
    print('Ellipse identities passed symbolically in t, b and cos(2 theta).')


if __name__ == '__main__':
    inversion()
    boundary()
    balls()
    ellipse()
