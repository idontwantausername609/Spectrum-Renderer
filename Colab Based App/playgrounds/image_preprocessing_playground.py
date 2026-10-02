import imageio.v3 as iio
import cv2
import matplotlib.pyplot as plt
import numpy as np
import skimage as ski
from skimage import data
from skimage.color import rgb2gray
np.set_printoptions(threshold=np.inf)



he_pic = "he.JPEG"

he_img = iio.imread(uri="he.JPEG")
print(type(he_img))
print(he_img)


def he():
    helium = he_img
    return helium

og = he()
grey = rgb2gray(og)

fig, axes = plt.subplots(1, 2, figsize=(8, 4))
ax = axes.ravel()

ax[0].imshow(og)
ax[0].set_title("Original")
ax[1].imshow(grey, cmap=plt.cm.gray)
ax[1].set_title("Grayscale")

fig.tight_layout()
plt.show()


