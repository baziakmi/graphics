import numpy as np
import cv2 
import time
import os
from render_img import render_img

def save_image(filename, img_rgb):
    img_bgr = cv2.cvtColor((img_rgb * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
    cv2.imwrite(filename, img_bgr)

os.chdir(os.path.dirname(os.path.abspath(__file__)))

data = np.load('hw1.npy', allow_pickle=True).item()

faces = data['t_pos_idx']
vertices = data['v_pos2d']
vcolors = data['v_clr']
uvs = data['v_uvs']
depth = data['depth']

textImg = cv2.imread('loony-repeat.png')
if textImg is not None:
    #textImg = cv2.flip(textImg, 0)
    textImg = cv2.cvtColor(textImg, cv2.COLOR_BGR2RGB) 
    textImg = textImg.astype(np.float32) / 255.0
else:
    print("Warning: random_img.jpg not found. Using dummy texture.")
    textImg = np.random.rand(512, 512, 3).astype(np.float32)

render_times = []

start = time.time()
img_texture = render_img(faces, vertices, vcolors, uvs, depth, 't', textImg)
render_times.append(("Texture", time.time() - start))

img_texture = cv2.flip(img_texture, 0)

save_image('texture_output.png', img_texture)

for method, duration in render_times:
    print(f"{method} rendering time: {duration:.4f} seconds")

cv2.waitKey(0)
cv2.destroyAllWindows()