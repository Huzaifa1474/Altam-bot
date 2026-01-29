# Text-to-Speech Converter

This is a simple Python application that converts text to MP3 audio files using `pyttsx3` (a text-to-speech conversion library) and provides a graphical user interface (GUI) built with Tkinter.

## Features

- **Voice Profiles**: Quickly switch between predefined voice settings like "Standard Male" and "Deep & Commanding Male" for a masculine and engaging audio experience.
- **Customizable Voice Settings**: Adjust pitch, speed, and volume using dedicated sliders to fine-tune the generated voice.
- **Play Last Audio**: Listen to the most recently generated audio directly within the application.
- **Quick Save**: Instantly save the generated audio to a default 'downloads' folder.
- User-friendly GUI with a text input area, a "Generate Audio" button, a file save dialog, and controls for pitch, speed, and volume.
- Progress indicator during audio generation.
- Audio enhancement for deeper, clearer, and more commanding voice characteristics.
- Error handling and user feedback.

## Installation

Follow these steps to set up and run the application:

1.  **Clone the repository (if applicable) or download the project files.**

    If you have Git installed, you can clone the repository using:
    ```bash
    git clone <repository_url>
    cd MyTTSAp
    ```
    Otherwise, download the `app.py` and `requirements.txt` files into a folder named `MyTTSAp`.

2.  **Create a virtual environment (recommended):**

    It's good practice to use a virtual environment to manage dependencies.
    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**

    -   **On Windows:**
        ```bash
        .\venv\Scripts\activate
        ```
    -   **On macOS/Linux:**
        ```bash
        source venv/bin/activate
        ```

4.  **Install the required dependencies:**

    With the virtual environment activated, install the libraries listed in `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

5.  **Install FFmpeg and FFprobe:**

    `pydub` (used for audio processing) requires FFmpeg and FFprobe to be installed on your system and accessible in your system's PATH. You can download them from the official FFmpeg website:
    <mcurl name="FFmpeg Official Website" url="https://ffmpeg.org/download.html"></mcurl>

    -   **Windows:** Download a build (e.g., from <mcurl name="Gyan's Builds" url="https://www.gyan.dev/ffmpeg/builds/"></mcurl>), extract it, and add the `bin` directory to your system's PATH environment variable.
    -   **macOS:** Use Homebrew: `brew install ffmpeg`
    -   **Linux:** Use your distribution's package manager (e.g., `sudo apt install ffmpeg` on Debian/Ubuntu, `sudo dnf install ffmpeg` on Fedora).

    Verify installation by running `ffmpeg -version` and `ffprobe -version` in your terminal.

## Usage

1.  **Run the application:**

    ```bash
    python app.py
    ```

2.  **Enter text:**

    Type or paste the text you want to convert into the large text area.

3.  **Select Voice Profile (Optional):**

    Choose a predefined voice profile from the dropdown (e.g., "Deep & Commanding Male") to apply a set of recommended settings.

4.  **Generate Audio:**

    Click the "Generate Audio" button. A file save dialog will appear.

5.  **Save MP3:**

    Choose the desired location and filename for your MP3 audio file and click "Save".

6.  **Play Last Audio:**

    After generating audio, click the "Play Last Audio" button to listen to it directly within the application.

7.  **Quick Save:**

    After generating audio, click the "Quick Save" button to save the audio instantly to a `downloads` folder created within the application's directory.

8.  **Enjoy your audio!**

    The application will show a progress indicator during generation and notify you upon completion or if an error occurs.

## Folder Structure

```
MyTTSAp/
├── app.py
├── requirements.txt
└── README.md
```

## Notes

- The application works offline as `pyttsx3` utilizes pre-installed TTS engines on your system.
-   The generated MP3 files can be played offline after they are saved.
-   **Voice Optimization Settings:**
    -   **Pitch:** Adjust the pitch slider to lower values (e.g., 0.8-0.9) for a deeper, more masculine tone.
    -   **Speed:** Adjust the speed slider to find an optimal pace for clarity and engagement. Values around 1.0-1.1 are often good.
    -   **Volume:** Use the volume slider to normalize or boost the audio level. `pydub`'s `normalize()` function is also applied for consistent volume.
    -   **Quality:** The application exports MP3s with the highest quality setting (`-q:a 0`).

    While `pyttsx3` provides the base voice, `pydub` is used to apply post-processing for enhanced depth, clarity, and commanding character. `pyttsx3` allows for selection of available male voices on your system, and pitch shifting is simulated by adjusting the frame rate and resampling for noticeable effects with minor adjustments.