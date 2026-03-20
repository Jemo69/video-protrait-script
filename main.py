import subprocess
import mimetypes
import multiprocessing
import os


def main():
    path = input("Enter the path to the video file: ")
    os.chdir(path)
    list_dir = os.listdir()
    for f in list_dir:
        print(f"{f}")
    video: str = input("Enter the video file name: ")
    output_path = f"{video}-portrait.mp4"
    if video == ".":
        for f in list_dir:
            if mimetypes.guess_type(f)[0] == "video/mp4":
                tasks = []
                output_path = f"{f}-portrait.mp4"
                tasks.append((f, output_path))

                with multiprocessing.Pool(
                    processes=multiprocessing.cpu_count()
                ) as pool:
                    results = pool.starmap(convert_to_portrait, tasks)
    else:
        convert_to_portrait(video, output_path)


def convert_to_portrait(input_path, output_path):
    # Construct the command
    command = [
        "ffmpeg",
        "-i",
        input_path,
        "-vf",
        "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2",
        "-c:a",
        "copy",
        "-y",  # Overwrite output file if it exists
        output_path,
    ]

    try:
        # Run the command
        subprocess.run(command, check=True)
        print(f"Successfully created: {output_path}")
    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e}")
    except FileNotFoundError:
        print("Error: ffmpeg is not installed or not found in system PATH.")


# Example usage


if __name__ == "__main__":
    main()
