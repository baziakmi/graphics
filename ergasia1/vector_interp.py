import numpy as np

def vector_interp(p1,p2,V1,V2,coord,dim):
    if((p1[0] == p2[0]) ) and (dim == 1):
        return V1
    elif ((p1[1] == p2[1])) and (dim == 2):
        return V1 
    #an x1=x2 h y1=y2 tote epistrofh V1, gia apofugh diaireshs me mhden

    if dim == 1 : #grammikh parembolh gia dim=1 me x gia dim=2 me y
        coeficient = (coord-p1[0])/(p2[0]-p1[0])
        return V1 + coeficient * (V2 - V1)
    elif dim == 2:
        coeficient = (coord-p1[1])/(p2[1]-p1[1])
        return V1 + coeficient * (V2 - V1)
    else:
     print("Wrong number of dimensions")