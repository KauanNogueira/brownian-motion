import os
import numpy as np
import matplotlib.pyplot as plt

out_folder = 'frames'
os.makedirs(out_folder, exist_ok=True)

margin = 0.3
pts = []

for i in range(0, 200, 20):
    for j in range(0, 200, 20):
       pts.append([i+10, j+10]) 

pts = np.array(pts, float)
# plt.plot(pts[:, 0], pts[:, 1], 'o')
# plt.margins(margin)

dr = np.random.normal(size=2)
unit_dr = dr/(np.linalg.norm(dr))

for time in range(600):

    file_path = os.path.join(out_folder, f'{time:03d}.png')

    update, = plt.plot(pts[:, 0], pts[:, 1], 'o')
    plt.savefig(file_path)

    for step in range(len(pts)):
        dr = np.random.normal(size=2)
        unit_dr = dr/(np.linalg.norm(dr))
        pts[step] = pts[step] + unit_dr

    update.remove()
    
    
    