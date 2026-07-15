# Plot a Bar Chart of Class Distribution
import os
import matplotlib.pyplot as plt
dataset_path = r'E:\ASDF\Desktop\ACTIVITY2\archive\seg_train\seg_train'
classes = os.listdir(dataset_path)

class_names = []
image_counts = []

for class_name in classes:
    class_folder = os.path.join(dataset_path, class_name)
    class_names.append(class_name)
    image_counts.append(len(os.listdir(class_folder)))

plt.figure(figsize=(10, 5))
plt.bar(class_names, image_counts, color='pink')
plt.title('Number of Images Per Class')
plt.xlabel('Class')
plt.ylabel('Number of Images')
plt.tight_layout()
plt.show()