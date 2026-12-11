import cv2
import numpy as np
import matplotlib.pyplot as plt
from google.colab import files


print("Upload an image:")
uploaded = files.upload()

filename = list(uploaded.keys())[0]


img = cv2.imread(filename)


if img is None:
    raise ValueError("Image could not be loaded!")



gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

print("Image loaded successfully!")


plt.figure(figsize=(6, 5))
plt.imshow(gray, cmap='gray')
plt.title("Original Grayscale Image")
plt.axis("off")
plt.show()



def fitness(threshold, image):

    t = int(np.clip(threshold, 0, 255))


    background = image[image <= t]
    foreground = image[image > t]

    if len(background) == 0 or len(foreground) == 0:
        return 0


    w0 = len(background) / image.size
    w1 = len(foreground) / image.size


    m0 = np.mean(background)
    m1 = np.mean(foreground)


    score = w0 * w1 * (m0 - m1) ** 2

    return score




def pso(image, n_particles=20, iterations=50):


    positions = np.random.uniform(0, 255, n_particles)


    velocities = np.zeros(n_particles)


    pbest = positions.copy()

    pbest_scores = np.array([
        fitness(p, image) for p in positions
    ])


    gbest_index = np.argmax(pbest_scores)

    gbest = pbest[gbest_index]
    gbest_score = pbest_scores[gbest_index]


    w = 0.7
    c1 = 1.5
    c2 = 1.5


    for i in range(iterations):

        for j in range(n_particles):

            r1 = np.random.random()
            r2 = np.random.random()


            velocities[j] = (
                w * velocities[j]
                + c1 * r1 * (pbest[j] - positions[j])
                + c2 * r2 * (gbest - positions[j])
            )


            positions[j] += velocities[j]


            positions[j] = np.clip(
                positions[j], 0, 255
            )


            score = fitness(positions[j], image)


            if score > pbest_scores[j]:

                pbest[j] = positions[j]
                pbest_scores[j] = score


            if score > gbest_score:

                gbest = positions[j]
                gbest_score = score

        print(
            f"Iteration {i+1}: "
            f"Best Fitness = {gbest_score:.2f}, "
            f"Threshold = {int(gbest)}"
        )

    return int(round(gbest))




best_threshold = pso(
    gray,
    n_particles=20,
    iterations=50
)

print("\nOptimal Threshold:", best_threshold)




ret, segmented = cv2.threshold(
    gray,
    best_threshold,
    255,
    cv2.THRESH_BINARY
)




plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(gray, cmap='gray')
plt.title("Original Grayscale Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(segmented, cmap='gray')
plt.title("PSO Segmented Image")
plt.axis("off")

plt.tight_layout()
plt.show()




plt.figure(figsize=(9, 4))

plt.hist(gray.ravel(), bins=256, range=(0, 256),
         color='gray')

plt.axvline(
    best_threshold,
    color='red',
    linestyle='dashed',
    label=f'PSO Threshold = {best_threshold}'
)

plt.title("Image Intensity Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Number of Pixels")
plt.legend()





cv2.imwrite("PSO_Segmented_Image.png", segmented)

print("\nImage segmentation completed successfully!")
print("Output saved as PSO_Segmented_Image.png")


files.download("PSO_Segmented_Image.png")
