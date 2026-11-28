\\ Calcula los signos desde las curvas, incluyendo la reduccion y el lugar 2.
verificar_curvas(limite)={
  my(total=0, impares=0, aciertos=0, inertes=0, aciertos_inertes=0);
  for(n=1, limite,
    if(!issquarefree(n), next);
    my(curva=ellinit([-n^2, 0]), signo=ellrootno(curva), producto=1, solo_inertes=(n>1));
    if(signo != if(n%8<=3, 1, -1), error("signo global, n=", n));
    foreach(factor(n)[,1], p,
      if(p%4!=3, solo_inertes=0);
      if(p==2, next);
      my(local=ellrootno(curva,p), datos=elllocalred(curva,p));
      if(local!=kronecker(-1,p) || datos[2]!=-1 || datos[4]!=4,
        error("reduccion impar, n=", n, ", p=", p));
      producto*=local;
      impares++;
    );
    if(signo!=-ellrootno(curva,2)*producto, error("producto, n=", n));
    total++;
    aciertos+=(signo==producto);
    inertes+=solo_inertes;
    aciertos_inertes+=solo_inertes*(signo==producto);
  );
  if([total, aciertos, inertes, aciertos_inertes]!=[3042,2028,724,357],error("tabla"));
  print(total," curvas, ",impares," lugares impares de mala reduccion, ",aciertos," y ",aciertos_inertes," aciertos");
}
iferr(verificar_curvas(5000), E, print(E);quit(1));
quit(0);
