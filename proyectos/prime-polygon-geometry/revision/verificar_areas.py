"""Contrasta la expansión con triángulos inscritos en la parametrización por soporte."""
import mpmath as mp


def area_ratio(m, eps, phase):
    alpha = 2*mp.pi/3
    force = -m+mp.cot(alpha)*mp.sin(m*alpha)
    amplitude = force/(2*mp.sin(m*alpha/2)**2)
    points = []
    for j in range(3):
        angle = phase+j*alpha
        # Polar direction = normal direction + eps*f' + O(eps**2).
        normal = angle+eps*(amplitude+m)*mp.sin(m*angle)
        h = 1+eps*mp.cos(m*normal)
        hp = -m*eps*mp.sin(m*normal)
        points.append((h+1j*hp)*mp.exp(1j*normal))
    polygon = sum((points[i].conjugate()*points[(i+1)%3]).imag for i in range(3))/2
    body = mp.pi*(1+(1-m*m)*eps**2/2)
    return polygon/body / (3*mp.sin(alpha)/(2*mp.pi))


if __name__=="__main__":
    mp.mp.dps=70
    eps=mp.mpf("1e-12")
    for m,expected in ((2,0),(4,6),(8,18),(16,90),(32,330),(64,1386)):
        for phase in (mp.mpf(0),mp.mpf("0.13"),mp.mpf("0.71")):
            symmetric=(area_ratio(m,eps,phase)+area_ratio(m,-eps,phase)-2)/(2*eps**2)
            assert abs(symmetric-expected)<mp.mpf("1e-10")
    print("Seis modos, tres fases y ambos signos de la perturbación comprobados.")
