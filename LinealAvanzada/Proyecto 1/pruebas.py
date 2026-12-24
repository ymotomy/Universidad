import numpy as np

def gran_schmidt(list_v):
    base_ortonormal = [list_v[0] / np.linalg.norm(list_v[0])]
    for i in range(1, len(list_v)):
        v_n = list_v[i]
        for j in range(i):
            v_aux = base_ortonormal[j]
            v_n -=  v_aux * (v_n @ v_aux)
        v_n = v_n / np.linalg.norm(v_n)
        base_ortonormal.append(v_n)
    return base_ortonormal

def es_ortonormal(base):
    for vector in base:
        if np.round(np.linalg.norm(vector), 4) != 1:
            return "no es ortonormal"
    return "es ortonormal"

def es_ortogonal(base):
    for vector_i in base:
        for vector_j in base:
            if (vector_i != vector_j).all():
                print(np.round(vector_i @ vector_j, 3))
                if np.round(vector_i @ vector_j, 4) != 0:
                    return "no es ortogonal"
    return "es ortogonal"

e = 10 ** (-12)

v1 = [1+e, 1, 1]
v2 = [1, 1+e, 1]
v3 = [1, 1, 1+e]
v = [v1, v2, v3]

bo = gran_schmidt(v)

print(es_ortogonal(bo))
