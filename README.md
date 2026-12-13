# B-spline registration between CT and CBCT of the same patient using NiftyReg. CT–CBCT pairs need affine registration before using the B-spline.


# Create environment
conda env create -f environment.yml

# Activate
conda activate medical_reg

# Search for bin anywhere in your environment (This address is needed in bspline.py.)
find /path/to/miniconda3/envs/medical_reg/bin 


# Data organization

![alt text](image.png)

Each patient folder contains a CT and several CBCTs.


# Run the script
python bspline.py



NCC will be saved for each patient in the dataDeformed folder as ncc_scores.txt. The final average NCC will also be printed at the end.


# For more information on the B-spline command in NiftyReg, use:
reg_f3d --help

---

## Author

**Shima Sargordi**, AI / ML Engineer, Montreal

[Website](https://shsargordi.github.io) | [LinkedIn](https://www.linkedin.com/in/shima-sargordi-6486597a) | [GitHub](https://github.com/shsargordi)
