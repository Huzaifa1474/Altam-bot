import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pydub import AudioSegment
from pydub.playback import play
import os
import tempfile
import datetime # Added for quick save filename generation
import asyncio
import threading
import edge_tts

# Global variable to store the path to ffmpeg/ffprobe
# You might need to set this explicitly if ffmpeg/ffprobe are not in your PATH
# For example: AudioSegment.converter = "C:\\path\\to\\ffmpeg.exe"
# AudioSegment.ffmpeg = "C:\\path\\to\\ffmpeg.exe"
# AudioSegment.ffprobe = "C:\\path\\to\\ffprobe.exe"

class TextToSpeechApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text-to-Speech Converter")
        self.root.geometry("700x550")



        self.create_widgets()

    def create_widgets(self):
        # Text input area
        self.text_label = ttk.Label(self.root, text="Enter text here:")
        self.text_label.pack(pady=5)

        self.text_input = tk.Text(self.root, wrap="word", height=10, width=70)
        self.text_input.pack(pady=5)

        # Voice Profiles
        self.voice_profiles = {
            "Standard Male": {"pitch": 1.0, "speed": 1.0, "volume": 0.0},
            "Deep & Commanding Male": {"pitch": 0.85, "speed": 1.05, "volume": 3.0}
        }

        profile_frame = ttk.LabelFrame(self.root, text="Voice Profile")
        profile_frame.pack(pady=5, padx=10, fill="x")

        self.profile_label = ttk.Label(profile_frame, text="Select Profile:")
        self.profile_label.pack(side="left", padx=5)

        self.profile_combobox = ttk.Combobox(profile_frame, values=list(self.voice_profiles.keys()), state="readonly")
        self.profile_combobox.set("Standard Male") # Default profile
        self.profile_combobox.pack(side="left", padx=5, fill="x", expand=True)
        self.profile_combobox.bind("<<ComboboxSelected>>", self.apply_profile)

        # Voice Settings
        settings_frame = ttk.LabelFrame(self.root, text="Custom Voice Settings")
        settings_frame.pack(pady=10, padx=10, fill="x")

        # Pitch Control
        self.pitch_label = ttk.Label(settings_frame, text="Pitch (x):")
        self.pitch_label.grid(row=0, column=0, padx=5, pady=2, sticky="w")
        self.pitch_var = tk.DoubleVar(value=1.0) # Default pitch
        self.pitch_slider = ttk.Scale(settings_frame, from_=0.5, to=1.5, orient="horizontal", variable=self.pitch_var, command=self.update_pitch_label)
        self.pitch_slider.grid(row=0, column=1, padx=5, pady=2, sticky="ew")
        self.pitch_value_label = ttk.Label(settings_frame, text=f"{self.pitch_var.get():.2f}")
        self.pitch_value_label.grid(row=0, column=2, padx=5, pady=2, sticky="w")

        # Speed Control
        self.speed_label = ttk.Label(settings_frame, text="Speed (x):")
        self.speed_label.grid(row=1, column=0, padx=5, pady=2, sticky="w")
        self.speed_var = tk.DoubleVar(value=1.0) # Default speed
        self.speed_slider = ttk.Scale(settings_frame, from_=0.7, to=1.3, orient="horizontal", variable=self.speed_var, command=self.update_speed_label)
        self.speed_slider.grid(row=1, column=1, padx=5, pady=2, sticky="ew")
        self.speed_value_label = ttk.Label(settings_frame, text=f"{self.speed_var.get():.2f}")
        self.speed_value_label.grid(row=1, column=2, padx=5, pady=2, sticky="w")

        # Volume Control
        self.volume_label = ttk.Label(settings_frame, text="Volume (dB):")
        self.volume_label.grid(row=2, column=0, padx=5, pady=2, sticky="w")
        self.volume_var = tk.DoubleVar(value=0.0) # Default volume (no change)
        self.volume_slider = ttk.Scale(settings_frame, from_=-10.0, to=10.0, orient="horizontal", variable=self.volume_var, command=self.update_volume_label)
        self.volume_slider.grid(row=2, column=1, padx=5, pady=2, sticky="ew")
        self.volume_value_label = ttk.Label(settings_frame, text=f"{self.volume_var.get():.1f}")
        self.volume_value_label.grid(row=2, column=2, padx=5, pady=2, sticky="w")

        settings_frame.columnconfigure(1, weight=1)

        # Action Buttons
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10)

        self.generate_button = ttk.Button(button_frame, text="Generate Audio", command=self.generate_audio)
        self.generate_button.pack(side="left", padx=5)

        self.play_button = ttk.Button(button_frame, text="Play Last Audio", command=self.play_audio, state=tk.DISABLED) # Disabled until audio is generated
        self.play_button.pack(side="left", padx=5)

        self.quick_save_button = ttk.Button(button_frame, text="Quick Save", command=self.quick_save_audio, state=tk.DISABLED) # Disabled until audio is generated
        self.quick_save_button.pack(side="left", padx=5)

        # Progress indicator (initially hidden)
        self.progress_label = ttk.Label(self.root, text="")
        self.progress_label.pack(pady=5)

        self.progress_bar = ttk.Progressbar(self.root, orient="horizontal", length=300, mode="determinate")
        self.progress_bar.pack(pady=5)
        self.progress_bar.pack_forget() # Hide initially


    def update_pitch_label(self, event=None):
        self.pitch_value_label.config(text=f"{self.pitch_var.get():.2f}")

    def update_speed_label(self, event=None):
        self.speed_value_label.config(text=f"{self.speed_var.get():.2f}")

    def update_volume_label(self, event=None):
        self.volume_value_label.config(text=f"{self.volume_var.get():.1f}")

    def apply_profile(self, event=None):
        selected_profile_name = self.profile_combobox.get()
        profile = self.voice_profiles.get(selected_profile_name)
        if profile:
            self.pitch_var.set(profile["pitch"])
            self.speed_var.set(profile["speed"])
            self.volume_var.set(profile["volume"])
            self.update_pitch_label()
            self.update_speed_label()
            self.update_volume_label()

    def play_audio(self):
        if self.current_audio:
            try:
                play(self.current_audio)
            except Exception as e:
                messagebox.showerror("Playback Error", f"Failed to play audio: {e}\n\nPlease ensure you have a suitable audio player installed and configured for pydub (e.g., ffplay).")
        else:
            messagebox.showwarning("No Audio", "No audio has been generated yet to play.")

    def quick_save_audio(self):
        if not self.current_audio:
            messagebox.showwarning("No Audio", "No audio has been generated yet to save.")
            return

        # Define a default save directory (e.g., a 'downloads' folder in the app's directory)
        downloads_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
        os.makedirs(downloads_dir, exist_ok=True)

        # Generate a unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_filename = f"tts_audio_{timestamp}.mp3"
        quick_save_path = os.path.join(downloads_dir, default_filename)

        try:
            self.current_audio.export(quick_save_path, format="mp3", parameters=["-q:a", "0"])
            messagebox.showinfo("Quick Save Success", f"Audio quickly saved to {quick_save_path}")
        except Exception as e:
            messagebox.showerror("Quick Save Error", f"Failed to quick save audio: {e}")

    def generate_audio(self):
        text = self.text_input.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Input Error", "Please enter some text to convert.")
            return

        output_file_path = filedialog.asksaveasfilename(
            defaultextension=".mp3",
            filetypes=[("MP3 files", "*.mp3"), ("All files", "*.*")],
            title="Save Audio As"
        )

        if not output_file_path:
            return # User cancelled save dialog

        self.progress_label.config(text="Generating audio...")
        self.progress_bar.pack()
        self.progress_bar.start()

        # Disable buttons during generation
        self.generate_button.config(state=tk.DISABLED)
        self.play_button.config(state=tk.DISABLED)
        self.quick_save_button.config(state=tk.DISABLED)

        # Run the audio generation in a separate thread
        threading.Thread(target=self._generate_audio_thread, args=(text, output_file_path)).start()

    def _generate_audio_thread(self, text, output_file_path):
        try:
            # Using asyncio to run edge-tts
            asyncio.run(self._generate_audio_async(text, output_file_path))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Generation Error", f"Failed to generate audio: {e}"))
        finally:
            self.root.after(0, self._reset_ui)

    async def _generate_audio_async(self, text, output_file_path):
        voice = "en-US-GuyNeural"  # Specified masculine, deep, natural-sounding voice
        output_format = "mp3"      # Output format

        try:
            communicate = edge_tts.Communicate(text, voice)
            with open(output_file_path, "wb") as file:
                async for chunk in communicate.stream():
                    if chunk["type"] == "audio":
                        file.write(chunk["data"])
                    elif chunk["type"] == "WordBoundary":
                        # Optional: Update progress bar based on word boundaries
                        pass

            # Load the generated audio for playback and quick save
            self.current_audio = AudioSegment.from_file(output_file_path, format=output_format)
            self.root.after(0, lambda: messagebox.showinfo("Success", "Audio generated and saved successfully!"))

        except Exception as e:
            raise Exception(f"Edge-TTS generation failed: {e}")

    def _reset_ui(self):
        self.progress_bar.stop()
        self.progress_bar.pack_forget()
        self.progress_label.config(text="")
        self.generate_button.config(state=tk.NORMAL)
        self.play_button.config(state=tk.NORMAL)
        self.quick_save_button.config(state=tk.NORMAL)



if __name__ == "__main__":
    root = tk.Tk()
    app = TextToSpeechApp(root)
    root.mainloop()