import os
import subprocess

# B-spline registration of CT to each CBCT for all patients
niftyReg_add = '/.../miniconda3/envs/medical_reg/bin/'
base_dir = '/.../NiftyReg/data' # read the data from this address
output_base_dir = '/.../NiftyReg/dataDeformed/' # Saving address

# Create output base directory if it doesn't exist
os.makedirs(output_base_dir, exist_ok=True)

# Get all subdirectories in the base directory (patient folders)
patient_folders = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d))]

for patient_id in patient_folders:
    patient_dir = os.path.join(base_dir, patient_id)
    ct_path = os.path.join(patient_dir, "ct.nii.gz")
    cbct_raw_dir = os.path.join(patient_dir, "cbct_raw")
    
    # Skip if CT file or CBCT directory doesn't exist
    if not os.path.exists(ct_path) or not os.path.exists(cbct_raw_dir):
        print(f"Skipping {patient_id}: CT file or CBCT directory not found")
        continue
    
    # Create output directory for this patient
    patient_output_dir = os.path.join(output_base_dir, patient_id)
    os.makedirs(patient_output_dir, exist_ok=True)
    
    # List all CBCT files
    cbct_files = [f for f in os.listdir(cbct_raw_dir) if f.endswith('.nii.gz')]
    
    print(f"Processing patient {patient_id}: registering CT to {len(cbct_files)} CBCT images")
    
    # Keep track of NCC scores for this patient
    patient_ncc_scores = []
    
    for cbct_file in sorted(cbct_files):
        cbct_path = os.path.join(cbct_raw_dir, cbct_file)
        
        # Output filenames
        cbct_name = os.path.splitext(os.path.splitext(cbct_file)[0])[0]  # Remove both .nii and .gz
        output_file = os.path.join(patient_output_dir, f"ct_to_{cbct_name}.nii.gz") # The deformed/warped CT image aligned to match each CBCT
        output_cpp = os.path.join(patient_output_dir, f"ct_to_{cbct_name}_cpp.nii.gz") # The control point grid that defines the B-spline deformation field
        
        # B-spline registration command/// pad = –5.0 is chosen empirically based on the minimum intensity range in the images
        reg_f3d = os.path.join(niftyReg_add, 'reg_f3d')
        command = f'"{reg_f3d}" -ref "{cbct_path}" -flo "{ct_path}" -cpp "{output_cpp}" -res "{output_file}" -be 0.005 -ln 3 -pad -5.0'

        # Execute registration
        print(f"Registering CT to {cbct_file}...")
        process = subprocess.run(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if process.returncode != 0:
            print(f"Error in registration: {process.stderr.decode()}")
            continue
        
        # Calculate NCC metric
        reg_measure = os.path.join(niftyReg_add, 'reg_measure')
        ncc_command = f'"{reg_measure}" -ref "{cbct_path}" -flo "{output_file}" -ncc'
        
        try:
            ncc_process = subprocess.run(ncc_command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if ncc_process.returncode == 0:
                # Extract NCC value from output
                ncc_output = ncc_process.stdout
                ncc_value = float(ncc_output.strip().split()[-1])
                print(f"NCC metric for {patient_id} CT to {cbct_name}: {ncc_value}")
                
                # Add NCC value to list
                patient_ncc_scores.append(ncc_value)
            else:
                print(f"Error calculating NCC: {ncc_process.stderr}")
        except Exception as e:
            print(f"Error processing NCC calculation: {str(e)}")
    
    # Calculate and print average NCC for this patient
    if patient_ncc_scores:
        average_ncc = sum(patient_ncc_scores) / len(patient_ncc_scores)
        print(f"Average NCC for patient {patient_id}: {average_ncc}")
        
        # Save NCC scores to a file
        with open(os.path.join(patient_output_dir, "ncc_scores.txt"), "w") as f:
            f.write(f"Average NCC: {average_ncc}\n\n")
            for i, score in enumerate(patient_ncc_scores):
                f.write(f"CBCT {i}: {score}\n")
    else:
        print(f"No NCC values calculated for patient {patient_id}")