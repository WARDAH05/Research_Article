#Display Sample Images
import os 
import matplotlib.pyplot as plt
dataset_path = r'E:\ASDF\Desktop\ACTIVITY2\archive\seg_train\seg_train'
import matplotlib.image as mpimg
classes = os.listdir(dataset_path)

fig, axes = plt.subplots(1, len(classes), figsize=(15, 3))

for ax, class_name in zip(axes, classes):
    class_folder = os.path.join(dataset_path, class_name)
    sample_image = os.path.join(class_folder, os.listdir(class_folder)[5])
    img = mpimg.imread(sample_image)
    ax.imshow(img)
    ax.set_title(class_name)
    ax.axis('off')

plt.suptitle('Sample Images from Each Class')
plt.tight_layout()
plt.show()