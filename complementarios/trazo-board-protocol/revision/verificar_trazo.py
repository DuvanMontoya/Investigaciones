import math
import numpy as np

h,d = 12.0,100.0
for raw in ([1,0,0],[1,2,3],[-4,1,2]):
    u = np.array(raw)/np.linalg.norm(raw)
    p = np.r_[np.array([20.,30.,-4.]),np.array([20.,30.,-4.])+d*u]
    for normalized in (False,True):
        def tip(x):
            v = x[3:]-x[:3]
            return x[:3]-h*v/(np.linalg.norm(v) if normalized else d)
        proj = np.eye(3)-np.outer(u,u) if normalized else np.eye(3)
        jac = np.hstack((np.eye(3)+h/d*proj,-h/d*proj))
        delta = 1e-4
        numeric = np.column_stack([(tip(p+delta*e)-tip(p-delta*e))/(2*delta) for e in np.eye(6)])
        np.testing.assert_allclose(numeric,jac,atol=2e-9)
        np.testing.assert_allclose(jac[:,:3]+jac[:,3:],np.eye(3),atol=1e-12)
        variance = u @ jac @ jac.T @ u
        assert math.isclose(variance,1 if normalized else (1+h/d)**2+(h/d)**2)
assert math.ceil(math.log(.05)/math.log(.95)) == 59
print("Seis jacobianos comprobados en tres orientaciones y umbral de Wilks reproducido.")
