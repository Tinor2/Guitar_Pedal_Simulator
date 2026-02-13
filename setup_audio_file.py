import soundfile as sf
import numpy as np
import os
from pathlib import Path

def prepare_audio_file(file_path: str):
    data, sample_rate = sf.read(file_path)

    # Handle both mono and stereo safely
    if data.ndim > 1:
        mono_data = np.mean(data, axis=1)
    else:
        mono_data = data

    return mono_data, sample_rate



def data_by_time(data: np.ndarray, sample_rate: int):
    duration = float(data.size) / float(sample_rate)

    time = np.linspace(
        0.0,
        duration,
        num=len(data),
        endpoint=False
    )

    # Convert all values to native Python types
    return [(float(t), float(d)) for t, d in zip(time, data)]

def data_by_index(data: np.ndarray):
    return data.tolist()

def display_data(data: list, length: int|None = None):
    if length is None:
        length = len(data)
    for i in range(length):
        print(data[i])

def audio_file_to_data(file_path: str):
    data, sample_rate = prepare_audio_file(file_path)
    data_by_index_data = data_by_index(data)
    return data_by_index_data, sample_rate

def data_to_audio_file(data: list[float], sample_rate: int, output_file: str = "output.wav"):
    """
    Save audio data to a WAV file with stereo output.
    
    Args:
        data: List of audio samples (mono) or list of (time, value) tuples
        sample_rate: Sample rate in Hz
        output_file: Output file path (default: "output.wav")
    """
    # If data is in (time, value) format, extract just the values
    if data and isinstance(data[0], (list, tuple)):
        data = [d[1] for d in data]
    
    # Convert list to numpy array
    audio_data = np.array(data, dtype=np.float32)
    
    # Convert mono to stereo by duplicating the mono channel
    if len(audio_data.shape) == 1:  # If mono
        stereo_data = np.column_stack((audio_data, audio_data))
    else:
        stereo_data = audio_data  # Already stereo
    
    # Normalize to prevent clipping
    max_val = np.max(np.abs(stereo_data))
    if max_val > 1.0:
        stereo_data = stereo_data / max_val * 0.99  # Scale to 99% of maximum to avoid clipping
    output_file = file_manager(output_file)
    # Write the file
    sf.write(output_file, stereo_data, sample_rate)
    print("Audio file saved to", output_file)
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
    data, sample_rate = audio_file_to_data("pentatonic_scale.wav")
    display_data(data[10:],20)
    sum = 0
    for amplitude in data:
        sum += abs(amplitude)
    sum /= len(data)
    print("Average amplitude: ", sum)
    print("Max amplitude", max(max(data), abs(min(data))))
    data_to_audio_file(data, sample_rate)