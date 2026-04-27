import numpy as np
from vector_interp import vector_interp
from f_shading import f_shading
from g_shading import g_shading
from t_shading import t_shading
 
def render_img(faces, vertices, vcolors, uvs, depth, shading, texImg):
    M = 512 
    N = 512 #diastaseis kamba

    canvas = np.ones((M, N, 3), dtype=np.float32) 
    #o cambas me vectorised arxikopoihsh

    triangle_depths_mean = np.mean(depth[faces], axis=1).flatten()
    #meso bathos korufwn kathe trigwnou

    sorted_depths = np.argsort(triangle_depths_mean)[::-1] 
    #sort apo megalutero se mikrotero

    for i in sorted_depths:
        indexes = faces[i]

        current_v = vertices[indexes]
        current_col = vcolors[indexes]
        current_uv = uvs[indexes]

        if (shading == 'f'): #Flat shading
            canvas = f_shading(canvas, current_v, current_col)
        elif (shading == 'g'): #Gouraud shading
            canvas = g_shading(canvas, current_v, current_col)
        elif (shading == 't'): #Shading me texture maps
            canvas = t_shading(canvas, current_v, current_uv, texImg)
        else : print("Wrong input for shading")

    return canvas
