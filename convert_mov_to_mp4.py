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
    mov_files = glob.glob('*.MOV') + glob.glob('*.mov')
    if not mov_files:
        print("No se encontraron archivos .MOV")
        return

    # Create 'mp4' directory if it doesn't exist
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mp4')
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
