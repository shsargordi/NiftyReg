# B-spline registration between CT and CBCT of the same patient using NiftyReg.
# CT–CBCT pairs need affine registration before using the B-spline.


# Create environment
conda env create -f environment.yml

# Activate
conda activate medical_reg

# Search for bin anywhere in your environment 
find /path/to/miniconda3/envs/medical_reg/bin 


# Data organization
The data organization example is shown below: 
![alt text](image.png)

Each patient folder contains a CT and several CBCT.


# Run the script
python bspline.py



NCC will be saved for each patient in the dataDeformed folder as ncc_scores.txt. The final average NCC will also be printed at the end.


# For more information on the B-spline command in NiftyReg, use:
reg_f3d --help