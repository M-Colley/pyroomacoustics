import matplotlib.pyplot as plt
import numpy as np

from pyroomacoustics import dB
from pyroomacoustics.directivities import (
    CardioidFamily,
    DirectionVector,
)
from pyroomacoustics.doa import spher2cart

ORIENTATION = DirectionVector(azimuth=0, colatitude=90, degrees=True)
LOWER_GAIN = -20

# plot each directivity
angles = np.linspace(start=0, stop=360, num=361, endpoint=True)
angles = np.radians(angles)

# plot each pattern
fig = plt.figure()
ax = plt.subplot(111, projection="polar")
for name, p in [
    ("FIGURE_EIGHT", 0),
    ("HYPERCARDIOID", 0.25),
    ("CARDIOID", 0.5),
    ("SUBCARDIOID", 0.75),
    ("OMNI", 1),
]:

    dir_obj = CardioidFamily(orientation=ORIENTATION, p=p)
    resp = dir_obj.get_response(angles, magnitude=True, degrees=False)
    resp_db = dB(np.array(resp))
    ax.plot(angles, resp_db, label=name)

plt.legend(bbox_to_anchor=(1, 1))
plt.ylim([LOWER_GAIN, 0])
ax.yaxis.set_ticks(np.arange(start=LOWER_GAIN, stop=5, step=5))
plt.tight_layout()
plt.show()
