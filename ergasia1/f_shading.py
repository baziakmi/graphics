import numpy as np

class Edge: #klash gia pleura
    def __init__(self, p1, p2):
        if(p1[1] == p2[1]):
            x_at_y = [p1[0], p2[0]]
            x_at_y.sort()
            inv_m = 0 #apofugh diaireshs me to 0, gia m=apeiro x(y+1) = x(y)
            y_min = p2[1]
            y_max = p1[1]
            x_at_ymin = x_at_y[0]
        elif(p1[1] > p2[1]):
            inv_m = (p1[0]-p2[0])/(p1[1]-p2[1])
            y_min = p2[1]
            y_max = p1[1]
            x_at_ymin = p2[0]
        else: 
            inv_m = (p2[0]-p1[0])/(p2[1]-p1[1])
            y_min = p1[1]
            y_max = p2[1]
            x_at_ymin = p1[0]

        self.y_min = y_min
        self.y_max = y_max
        self.x_current = x_at_ymin
        self.inv_m = inv_m
    def new_x(self):
        self.x_current += self.inv_m
        #prosthetoume ton oro inv_m sthn tetmhmenh twn upoloipwn shmeiwn,
        # gia na broume to x ths y + 1

def f_shading(img, vertices, vcolors):#img h eikona, vertices suntetagmenes koryfwn, vcolors rgb values twn korufwn
    updated_img = img
    colors_mean = []#mesor oros rgb koryfwn
    active_boundary_points = []#lista energwn oriakwn shmeiwn

    colors_mean = np.mean(vcolors, axis=0)#briskoume meso oro rgb

    rows, cols, _ = img.shape #arithmos grammwn kai sthlwn eikonas
    
    ymin = ymin = np.min(vertices[:, 1])
    ymax = ymax = np.max(vertices[:, 1])

    edge1 = Edge(vertices[0], vertices[1])
    edge2 = Edge(vertices[1], vertices[2])
    edge3 = Edge(vertices[2], vertices[0])
    all_edges = [edge1, edge2, edge3] #lista pleurwn

    for y in range(max(0, int(ymin)), min(rows, int(ymax))):
        active_boundary_points = [] #lista energwm akmwn

        for edge in all_edges:
            if edge.y_min <= y < edge.y_max:
                active_boundary_points.append(edge.x_current)

        active_boundary_points.sort()
        
        if len(active_boundary_points) >= 2:
            for x in range(max(0, int(active_boundary_points[0])), min(cols, int(active_boundary_points[1]))):
                updated_img[y, x] = colors_mean
        elif len(active_boundary_points) == 1:
            #eidikh periptwsh otan exoume mono ena shmeio 
                updated_img[y, int(active_boundary_points[0])] = colors_mean

        for edge in all_edges:
            if edge.y_min <= y < edge.y_max:
                edge.new_x()
    
    return updated_img