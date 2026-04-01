# MOV to MP4 Converter

This program converts all `.mov` video files in the current directory to `.mp4` format .

## Why was this created?
Videos recorded of the events/workshops on iPhone are saved in the `.mov` format. However, Movie Studio 14 (formerly Sony Vegas) does not accept `.mov` files directly, it does accept `.mp4`.

## How to use
1. Place your `.mov` files in the same folder as the script.

2.  Install dependencies (inside a virtual environment if desired)
    ```
    python -m venv your_ve_name
    .\your_ve_name\Scripts\activate
    pip install -r requirements.txt
    ```

3. Run the script:
   ```
   python convert_mov_to_mp4.py
   ```
4. The converted `.mp4` files will appear in a new `mp4` folder.

## Notes
- The script uses `ffmpeg` (bundled via `static_ffmpeg`) for conversion.
- Only `.mov` files in the script's directory are processed.
