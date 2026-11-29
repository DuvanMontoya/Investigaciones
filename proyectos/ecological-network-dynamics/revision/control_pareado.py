"""Diagnóstico posterior del error Monte Carlo de la referencia inicial."""
from fractions import Fraction

import numpy as np
from verificar_aquanet import PERCENTAGES


def largest_by_search(neighbors,order):
    total=0
    n=len(order)
    for f in PERCENTAGES:
        unseen=set(order[max(1,n*f//100):])
        biggest=0
        while unseen:
            queue=[unseen.pop()]
            for i in queue:
                added=neighbors[i] & unseen
                queue.extend(added)
                unseen.difference_update(added)
            biggest=max(biggest,len(queue))
        total+=biggest
    return Fraction(total,n*len(PERCENTAGES))


def initial_score(labels,sizes,order,depths):
    survivors=sizes.copy()
    previous=total=0
    for k in depths:
        for i in order[previous:k]:
            survivors[labels[i]]-=1
        total+=max(survivors)
        previous=k
    return total/(len(order)*len(depths))


def paired_sample(neighbors,rng,depths,labels,sizes,reference,simulate):
    scores=[]
    bounds=[]
    for i in range(80):
        order=rng.permutation(len(labels)).tolist()
        score=simulate(neighbors,order)
        bound=initial_score(labels,sizes,order,depths)
        assert score <= bound+1e-14
        if i == 0:
            assert abs(score-float(largest_by_search(neighbors,order)))<1e-14
        scores.append(score)
        bounds.append(bound)
    corrected=reference+np.mean(np.asarray(scores)-np.asarray(bounds))
    assert corrected <= reference+1e-14
    return np.mean(scores),np.mean(bounds),corrected


def singleton_variance(n,depths):
    # Varianza de la media normalizada para una sola permutación.
    expectation=Fraction()
    for j in depths:
        for k in depths:
            expectation+=Fraction(min(j,k),n)-Fraction(j*k,n*n)
    return expectation/(n*len(depths))**2


def test_singleton():
    for n in (12,20,64):
        ks=[max(1,n*f//100) for f in PERCENTAGES]
        scores=[Fraction(sum(n-k-1+int(rank<=k) for k in ks),n*len(ks)) for rank in range(1,n+1)]
        mean=sum(scores)/n
        assert sum((score-mean)**2 for score in scores)/n==singleton_variance(n,ks)
