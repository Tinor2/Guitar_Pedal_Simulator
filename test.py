import os
from pathlib import Path

def file_manager(output_file: str):
    output_dir = os.path.dirname(output_file)
    base_name = os.path.splitext(os.path.basename(output_file))[0]
    
    files = [f.name for f in Path(output_dir).iterdir() if f.is_file()]
    # Remove .wav extension from base_name if present
    if base_name.endswith(".wav"):
        base_name = base_name[:-4]
    
    # Find existing files that start with base_name
    existing_files = []
    for file in files:
        if file.startswith(base_name) and file.endswith(".wav"):
            existing_files.append(file)
    print(existing_files)
    if not existing_files:
        # No duplicates found, use original name
        return os.path.join(output_dir, base_name + ".wav")
    # Find the highest numbered file
    nums =[]
    for file in existing_files:
        if file == base_name + ".wav":
            nums.append(0)
        else:
            try:
                # Extract number from filename like "base_name_1.wav"
                num_part = file[len(base_name):-4]  # Remove base_name and .wav
                if num_part.startswith("_"):
                    num_part = num_part[1:]  # Remove underscore
                num = int(num_part)
                nums.append(num)
            except ValueError:
                continue
    max_num = max(nums)
    # Use next number
    next_num = max_num + 1
    final_name = f"{base_name}_{next_num}"
    
    return os.path.join(output_dir, final_name + ".wav")

if __name__ == "__main__":
    print(file_manager("output/output_arpegio.wav"))