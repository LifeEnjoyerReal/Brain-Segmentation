#Projekt Vmed

import os
import numpy as np
import nibabel as nib
import matplotlib.pyplot as plt


#t1w = np.transpose(np.asarray(nib.load("pat7_reg_T1.nii.gz").dataobj), (1, 0, 2))

t1 = nib.load("pat7_reg_T1.nii.gz")
IR = nib.load("pat7_reg_IR.nii.gz")
Flair = nib.load("pat7_reg_FLAIR.nii.gz")



#header Metadata of image
t1_header = t1.header
IR_header = IR.header
Flair_header = Flair.header



#print(t1_header)
IR_data = IR.get_fdata()
t1_data = t1.get_fdata()
Flair_data = Flair.get_fdata()

x_slice = t1_data[100, :, :]
y_slice = t1_data[:, 200, :]
z_slice = t1_data[:, :, 30]

slices = [x_slice, y_slice, z_slice]

fig, axes = plt.subplots(1, len(slices))
for i, slice in enumerate(slices):
    axes[i].imshow(slice.T, cmap="gray", origin="lower")

plt.show()

#print(type(t1_data))





