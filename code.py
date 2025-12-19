import splitfolders
import os

input_folder = "D:/aiml_project/dataset"
output_folder = "D:/aiml_project/split1"

# Ensure split1 folder exists
os.makedirs(output_folder, exist_ok=True)

# Split all files in the folder regardless of class
splitfolders.ratio(
    input_folder,
    output=output_folder,
    seed=42,
    ratio=(0.7, 0.1, 0.2),
    group_prefix=None  # This treats all files as a single group
)

print("Dataset successfully split into train/val/test")
