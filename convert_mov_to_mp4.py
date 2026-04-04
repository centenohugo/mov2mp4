import os
import glob
import subprocess
from static_ffmpeg import run

def convert_mov_to_mp4(input_file, output_file):
    ffmpeg, ffprobe = run.get_or_fetch_platform_executables_else_raise()
    subprocess.run([
        ffmpeg,
        "-i", input_file,
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "23",
        "-c:a", "aac",
        "-b:a", "128k",
        "-y",
        output_file
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    # Get the parent directory (one level above this script)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)

    # Recursively find all .mov and .MOV files from parent_dir
    mov_files = glob.glob(os.path.join(parent_dir, '**', '*.MOV'), recursive=True)
    mov_files += glob.glob(os.path.join(parent_dir, '**', '*.mov'), recursive=True)

    if not mov_files:
        print("No se encontraron archivos .MOV en el directorio superior ni en sus subdirectorios.")
        return

    # Create 'mp4' directory if it doesn't exist (next to the script)
    output_dir = os.path.join(script_dir, 'mp4')
    os.makedirs(output_dir, exist_ok=True)

    for mov_file in mov_files:
        mp4_file = os.path.splitext(os.path.basename(mov_file))[0] + '.mp4'
        output_path = os.path.join(output_dir, mp4_file)
        print(f"Converting {mov_file} -> {output_path}")
        try:
            convert_mov_to_mp4(mov_file, output_path)
            print(f"Completed: {output_path}")
        except Exception as e:
            print(f"Error converting {mov_file}: {e}")

if __name__ == '__main__':
    main()
