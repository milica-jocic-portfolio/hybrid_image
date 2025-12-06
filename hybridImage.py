import numpy as np
import matplotlib.pyplot as plt
from imageio import imwrite
from scipy.ndimage import gaussian_filter
from skimage.transform import resize
import imageio.v2 as imageio

#load images as float [0,1] in rgb order
im_lf = imageio.imread('dog.jpg').astype(np.float64) / 255.0
im_hf = imageio.imread('cat.jpg').astype(np.float64) / 255.0

#resize high-frequency image to match low-frequency
im_hf = resize(im_hf, im_lf.shape, anti_aliasing=True)

#display original photos
plt.figure(figsize=(12,8))

plt.subplot(2,3,1)
plt.imshow(im_lf)
plt.title('Low pass original')
plt.axis(False)

plt.subplot(2,3,2)
plt.imshow(im_hf)
plt.title('High pass original')
plt.axis(False)

#low pass filter
sigma_lp = 9
im_lp = gaussian_filter(im_lf, sigma=[sigma_lp, sigma_lp, 0])

plt.subplot(2,3,3)
plt.imshow(im_lp)
plt.title('Low pass filtered')
plt.axis(False)

#high pass filter
sigma_hp = 3.5
im2_lp = gaussian_filter(im_hf, sigma=[sigma_hp, sigma_hp, 0])
im_hp = im_hf - im2_lp

plt.subplot(2,3,4)
plt.imshow(im_hp + 0.5)
plt.title('High pass filtered')
plt.axis(False)

#hybrid image
w = 0.4
hybrid_image = w * im_lp + (1-w) * im_hp
hybrid_image = (hybrid_image - hybrid_image.min()) / (hybrid_image.max() - hybrid_image.min())

plt.figure(figsize=(12,8))
plt.imshow(hybrid_image)
plt.title('Hybrid image')
plt.axis(False)

plt.show()

#save outputs
imwrite('lowpass.jpg', (im_lp*255).astype(np.uint8))
imwrite('highpass.jpg', (im_hp*255).astype(np.uint8))
imwrite('hybrid.jpg', (hybrid_image*255).astype(np.uint8))
