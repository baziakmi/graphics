import numpy as np
from vector_interp import vector_interp

class Edge:
    def __init__(self, p1, p2, uv, index1, index2):
        u1v1 = uv[index1]
        u2v2 = uv[index2]

        if(p1[1] == p2[1]):
            x_at_y = [p1[0], p2[0]]
            x_at_y.sort()
            inv_m = 0 #apofugh diaireshs me to 0, gia m=apeiro x(y+1) = x(y)
            y_min = p2[1]
            y_max = p1[1]
            x_at_ymin = x_at_y[0]
            c_higher = u1v1
            c_lower = u2v2
            self.color_inv_uv = np.array([0.0, 0.0])
        elif(p1[1] > p2[1]):
            inv_m = (p1[0]-p2[0])/(p1[1]-p2[1])
            y_min = p2[1]
            y_max = p1[1]
            x_at_ymin = p2[0]
            c_higher = u1v1
            c_lower = u2v2
            self.color_inv_uv = (c_higher - c_lower) / (y_max - y_min)
        else: 
            inv_m = (p2[0]-p1[0])/(p2[1]-p1[1])
            y_min = p1[1]
            y_max = p2[1]
            x_at_ymin = p1[0]
            c_higher = u2v2
            c_lower = u1v1
            self.color_inv_uv = (c_higher - c_lower) / (y_max - y_min)

        self.y_min = y_min
        self.y_max = y_max
        self.x_current = x_at_ymin
        self.inv_m = inv_m
        self.color_current = np.array(c_lower, dtype=float)
    def new_x(self):
        self.x_current += self.inv_m#prosthetoume ton oro inv_m sthn tetmhmenh twn upoloipwn shmeiwn
        self.color_current += self.color_inv_uv

def t_shading(img, vertices, uv, textImg):
    updated_img = img

    rows, cols, _ = img.shape #diastaseis tou image

    K, L, _ = textImg.shape #diastaseis tou texture
    
    ymin = ymin = np.min(vertices[:, 1])
    ymax = ymax = np.max(vertices[:, 1])

    edge1 = Edge(vertices[0], vertices[1], uv, 0, 1)
    edge2 = Edge(vertices[1], vertices[2], uv, 1, 2)
    edge3 = Edge(vertices[2], vertices[0], uv, 2, 0)
    all_edges = [edge1, edge2, edge3]

    for y in range(max(0, int(ymin)), min(rows, int(ymax))):
        active_points_uvs = []

        for edge in all_edges:
            if edge.y_min <= y < edge.y_max:
                active_points_uvs.append([edge.x_current, edge.color_current])

        active_points_uvs.sort(key=lambda info: info[0])
        
        if len(active_points_uvs) >= 2:
            x1, u1v1 = active_points_uvs[0]
            x2, u2v2 = active_points_uvs[1]

            if abs(x2 - x1) < 1e-6:
                if 0 <= int(x1) < cols:
                    v_times_L = u1v1[0] * (L - 1)
                    u_times_K = (1.0 - u1v1[1]) * (K - 1)
                    v_times_L_round = int(round(v_times_L))
                    u_times_K_round = int(round(u_times_K))
                    v_times_L_cliped  = max(0, min(L - 1, v_times_L_round))
                    u_times_K_cliped = max(0, min(K - 1, u_times_K_round))

                    updated_img[y, int(x1)] = textImg[u_times_K_cliped, v_times_L_cliped]
            else:
                for x in range(max(0, int(x1)), min(cols, int(x2))):
                    current_uv = vector_interp([x1, y], [x2, y], u1v1, u2v2, x, 1)

                    v_times_L = current_uv[0] * (L - 1)
                    u_times_K = (1.0 - current_uv[1]) * (K - 1)
                    v_times_L_round = int(round(v_times_L))
                    u_times_K_round = int(round(u_times_K))
                    v_times_L_cliped  = max(0, min(L - 1, v_times_L_round))
                    u_times_K_cliped = max(0, min(K - 1, u_times_K_round))

                    updated_img[y, x] = textImg[u_times_K_cliped, v_times_L_cliped]
        
        elif len(active_points_uvs) == 1:
            x1, u1v1 = active_points_uvs[0]
            if 0 <= int(x1) < cols:
                v_times_L = u1v1[0] * (L - 1)
                u_times_K = (1.0 - u1v1[1]) * (K - 1)
                v_times_L_round = int(round(v_times_L))
                u_times_K_round = int(round(u_times_K))
                v_times_L_cliped  = max(0, min(L - 1, v_times_L_round))
                u_times_K_cliped = max(0, min(K - 1, u_times_K_round))

                updated_img[y, int(x1)] = textImg[u_times_K_cliped, v_times_L_cliped]

        for edge in all_edges:
            if edge.y_min <= y < edge.y_max:
                edge.new_x()
    
    return updated_img