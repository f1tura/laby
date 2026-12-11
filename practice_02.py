from math import acos, asin, atan, cos, exp, log, pi, sin, sqrt, tan


def cbrt(value):
    return abs(value)**(1 / 3) if value >= 0 else -abs(value)**(1 / 3)


FORMULAS = {
    0: lambda x, t: (9 * pi * t + 10 * cos(x)) * exp(x) / (sqrt(t) - abs(sin(t))),
    1: lambda x, y, z: 2 * cos(x - 2/3) / (0.5 + sin(y)**2) * (1 + z*z / (3 - z*z/5)),
    2: lambda x, y, z: cbrt(9 + (x-y)**2) / (x*x + y*y + 2) - exp(abs(x-y)) * tan(z)**3,
    3: lambda x, y, z: (1 + sin(x+y)**2) / abs(x - 2*y / (1 + x*x*y*y)) * x**abs(y) + cos(atan(1/z))**2,
    4: lambda x, y, z: abs(cos(x)-cos(y))**(1+2*sin(y)**2) * (1+z+z**2/2+z**3/3+z**4/4),
    5: lambda x, y, z: -sqrt(abs(x)) * log(y) * (x-y/2) + sin(atan(z))**2,
    6: lambda x, y, z: sqrt(10*(cbrt(x) + x**(y+2))) * (asin(z)**2 - abs(x-y)),
    7: lambda x, y, z: 5*atan(x) - acos(x)/4 * (x+3*abs(x-y)+x*x) / (abs(x-y)*z+x*x),
    8: lambda x, y, z: exp(abs(x-y))*abs(x-y)**(x+y)/(atan(x)+atan(z)) + cbrt(x**6+log(y)**2),
    9: lambda x, y, z: abs(x**(y/x)-cbrt(y/x)) + (y-x)*(cos(y)-z/(y-x))/(1+(y-x)**2),
    10: lambda x, y, z: 2**(-x)*sqrt(x+abs(y)**0.25)*cbrt(exp(x-1/sin(z))),
    11: lambda x, y, z: y**cbrt(abs(x)) + cos(y)**3 * abs(x-y)*(1+sin(z)**2/sqrt(x+y))/(exp(abs(x-y))+x/2),
    12: lambda x, y, z: 2**(y**x)+(3**x)**y - y*(atan(z)-1/3)/(abs(x)+1/(y*y+1)),
    13: lambda x, y, z: (y+cbrt(x-1))**0.25/(abs(x-y)*(sin(z)**2+tan(z))),
    14: lambda x, y, z: y**(x+1)/(cbrt(abs(y-2))+3) + (x+y/2)/(2*abs(x+y))*(x+1)**(-1/sin(z)),
    15: lambda x, y, z: (x**(y+1)+exp(y-1))/(1+x*abs(y-tan(z)))*(1+abs(y-x)) + abs(y-x)**2/2-abs(y-x)**3/3,
}

SAMPLES = {
    0: (10, 1),
    1: (14.26, -1.22, .035),
    2: (-4.5, .000075, -84.5),
    3: (.0374, -.825, 16),
    4: (4000, -.875, -.000475),
    5: (-15.246, .04642, 21),
    6: (.01655, -2.75, .15),
    7: (.1722, 6.33, .000325),
    8: (-.02235, 2.23, 15.221),
    9: (182.5, 18.225, -.03298),
    10: (.03981, -1625, .512),
    11: (6.251, .827, 25.001),
    12: (3.251, .325, .0000466),
    13: (17.421, .010365, 82800),
    14: (1.23, 15.4, 252),
    15: (2.444, .00869, -130),
}

if __name__ == "__main__":
    try:
        number = int(input("Номер формулы (Enter — вариант 8, 0 — пример, 1–15 — задания): ") or "8")
        sample = SAMPLES[number]
        names = "x t" if number == 0 else "x y z"
        raw = input(f"Введите {names} через пробел (Enter — значения из PDF): ").strip()
        values = tuple(map(float, raw.replace(",", ".").split())) if raw else sample
        if len(values) != len(sample):
            raise ValueError(f"Введите {len(sample)} чисел.")
        result = FORMULAS[number](*values)
        print(f"s = {result:.2f}")
    except (KeyError, ArithmeticError, ValueError, TypeError) as error:
        print(f"Не удалось вычислить выражение: {error}")

