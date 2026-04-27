import numpy as np
from vector_interp import vector_interp

class Edge:
    def __init__(self, p1, p2, vcolors, index1, index2):
        self.c1 = vcolors[index1]
        self.c2 = vcolors[index2]

        if(p1[1] == p2[1]):
            x_at_y = [p1[0], p2[0]]
            x_at_y.sort()
            inv_m = 0 #apofugh diaireshs me to 0, gia m=apeiro x(y+1) = x(y)
            y_min = p2[1]
            y_max = p1[1]
            x_at_ymin = x_at_y[0]
            c_higher = vcolors[index1]
            c_lower = vcolors[index2]
            self.color_inv_m = [0,0,0]
        elif(p1[1] > p2[1]):
            inv_m = (p1[0]-p2[0])/(p1[1]-p2[1])
            y_min = p2[1]
            y_max = p1[1]
            x_at_ymin = p2[0]
            c_higher = vcolors[index1]
            c_lower = vcolors[index2]
            self.color_inv_m = (c_higher - c_lower) / (y_max - y_min)
        else: 
            inv_m = (p2[0]-p1[0])/(p2[1]-p1[1])
            y_min = p1[1]
            y_max = p2[1]
            x_at_ymin = p1[0]
            c_higher = vcolors[index2]
            c_lower = vcolors[index1]
            self.color_inv_m = (c_higher - c_lower) / (y_max - y_min)

        self.y_min = y_min
        self.y_max = y_max
        self.x_current = x_at_ymin
        self.inv_m = inv_m
        self.color_current = np.array(c_lower, dtype=float)
    def new_x(self):
        self.x_current += self.inv_m
        #prosthetoume ton oro inv_m sthn tetmhmenh twn upoloipwn shmeiwn
        # gia na broume to x ths y + 1
        self.color_current += self.color_inv_m
        #to idio kanoume kai gia to xromma

def g_shading(img, vertices, vcolors):
    updated_img = img

    rows, cols, _ = img.shape
    
    ymin = ymin = np.min(vertices[:, 1])
    ymax = ymax = np.max(vertices[:, 1])

    edge1 = Edge(vertices[0], vertices[1], vcolors, 0, 1)
    edge2 = Edge(vertices[1], vertices[2], vcolors, 1, 2)
    edge3 = Edge(vertices[2], vertices[0], vcolors, 2, 0)
    all_edges = [edge1, edge2, edge3]

    for y in range(max(0, int(ymin)), min(rows, int(ymax))):
        active_points_colors = []

        for edge in all_edges:
            if edge.y_min <= y < edge.y_max:
                active_points_colors.append([edge.x_current, edge.color_current])

        active_points_colors.sort(key=lambda info: info[0])
        
        if len(active_points_colors) >= 2:
            x1, color1 = active_points_colors[0]
            x2, color2 = active_points_colors[1]

            if abs(x2 - x1) < 1e-6:
                if 0 <= int(x1) < cols:
                    updated_img[y, int(x1)] = color1
            else:
                for x in range(max(0, int(x1)), min(cols, int(x2))):
                    updated_img[y, x] = vector_interp([x1, y], [x2, y], color1, color2, x, 1)
                    # grammikh parembolh xromatwn pleurwn
        
        elif len(active_points_colors) == 1:
            x1, color1 = active_points_colors[0]
            if 0 <= int(x1) < cols:
                updated_img[y, int(x1)] = color1

        for edge in all_edges:
            if edge.y_min <= y < edge.y_max:
                edge.new_x()
    
    return updated_img