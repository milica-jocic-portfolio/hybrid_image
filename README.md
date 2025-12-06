# hybrid_image

Task setting:
On the basis of two images, it is necessary to create a hybrid image that we see differently from near and far. A hybrid image is created by adding the low-frequency components of one image and the high-frequency components of another image. For the realization of this task, the work that was used: A. Oliva, A. Torralba, P. Schyns, Hybrid images, ACM SIGGRAPH 2006

I used the given pictures of a dog and a cat to complete this task. A low-frequency filter has been applied to the image of the dog, so it can be seen from a distance, and a high-frequency filter has been applied to the image of the cat, so that it can be seen from a distance.

Input images:

Dod(original image): <img width="346" height="305" alt="image" src="https://github.com/user-attachments/assets/beb6a03b-5bc9-4c87-b330-c437f338a125" />
Cat(original image): <img width="348" height="306" alt="image" src="https://github.com/user-attachments/assets/87d558ca-7f40-486d-b5e2-87c7f2aafa37" />

Realization of the task:
The code is written in the Python programming language, I first loaded and displayed the original images. Then, for the low-pass filter, I used a 2d Gaussian function and got a blurred image of the dog:

![lowpass](https://github.com/user-attachments/assets/d503ed05-d0d1-4dd6-9a69-3ae144dbeb62)

I obtained the high-frequency image of the cat by subtracting the original image of the cat with the image of the cat filtered with a low-pass Gaussian filter. A smaller value was used for sigma than when filtering the dog image to retain details and edges.

![highpass](https://github.com/user-attachments/assets/edb18156-e149-4007-b091-86c78ba47e41)

In the end, I added both processed images and got a hybrid image. It was important to adjust the weighting coefficient w so as to obtain the desired results. I set w= 0.4, so the close up image of the cat comes to the fore.

Results:

<img width="641" height="564" alt="image" src="https://github.com/user-attachments/assets/70d585b0-d9f3-4137-90f1-a5b2268d7548" />

<img width="397" height="350" alt="image" src="https://github.com/user-attachments/assets/5aee7e8b-c969-4b27-ac97-d22a2760dffb" />

<img width="240" height="212" alt="image" src="https://github.com/user-attachments/assets/223d385c-79e3-4e40-8c8b-a37a486a2ec6" />

<img width="153" height="135" alt="image" src="https://github.com/user-attachments/assets/6e9a0697-06f7-4610-831f-6d6cc322ed1d" />

<img width="74" height="65" alt="image" src="https://github.com/user-attachments/assets/b75ff05b-afc8-4204-9a0e-a31f599d183b" />

<img width="46" height="40" alt="image" src="https://github.com/user-attachments/assets/5a3f29f4-51da-4b32-8597-d79d4449f957" />

<img width="33" height="29" alt="image" src="https://github.com/user-attachments/assets/73b3058d-30a2-4dc9-98b6-467d1058146e" />












