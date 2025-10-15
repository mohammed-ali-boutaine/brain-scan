import cv2

path = "data/cat.webp"

image = cv2.imread(path)

image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

# print(image)
print(image.shape)

