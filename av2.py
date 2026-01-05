import cv2

import pyaudio

import wave

import threading

import os

import ffmpeg

import datetime



# Audio recording parameters

FORMAT = pyaudio.paInt16
CHANNELS = 2
RATE = 44100
CHUNK = 1024
VIDEO_WIDTH = 1280
VIDEO_HEIGHT = 720

# AUDIO_OUTPUT_FILE = "audio.wav"

# VIDEO_OUTPUT_FILE = "output.mp4"

# FINAL_OUTPUT_FILE = f"{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"



AUDIO_OUTPUT_FILE = f"{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"

VIDEO_OUTPUT_FILE = f"{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"

FINAL_OUTPUT_FILE = f"{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.avi"



# Event to stop recording

stop_recording_event = threading.Event()



def record_audio():
   audio = pyaudio.PyAudio()
   stream = audio.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)
   frames = []
   print("AUD...")

   while not stop_recording_event.is_set():
    data = stream.read(CHUNK)

    frames.append(data)



   print("AUD stopped.")

   stream.stop_stream()

   stream.close()

   audio.terminate()



   # Save audio to file

   with wave.open(AUDIO_OUTPUT_FILE, 'wb') as wf:

    wf.setnchannels(CHANNELS)

    wf.setsampwidth(audio.get_sample_size(FORMAT))

    wf.setframerate(RATE)

    wf.writeframes(b''.join(frames))



def record_video():

   cap = cv2.VideoCapture(0) # Use the first webcam

   if not cap.isOpened():

    print("Error: Could not open webcam.")

    return



   # Set video resolution to 1920x1080 (Full HD)

   cap.set(cv2.CAP_PROP_FRAME_WIDTH, VIDEO_WIDTH)

   cap.set(cv2.CAP_PROP_FRAME_HEIGHT, VIDEO_HEIGHT)

   # Set frame rate to 30 FPS

   cap.set(cv2.CAP_PROP_FPS, 30)



   fourcc = cv2.VideoWriter_fourcc(*'mp4v')

   out = cv2.VideoWriter(VIDEO_OUTPUT_FILE, fourcc, 30.0, (VIDEO_WIDTH, VIDEO_HEIGHT))



   print("VD...")

   while not stop_recording_event.is_set():

    ret, frame = cap.read()

    if not ret:

      print("Error: Failed to capture frame.")

      break



    out.write(frame)



    # Check for 'q' key press to stop recording

    if cv2.waitKey(1) & 0xFF == ord('q'):

      stop_recording_event.set()



   print("VD stopped.")

   cap.release()

   out.release()

   cv2.destroyAllWindows()



def merge_audio_video():

   print("Merging...")

   input_video = ffmpeg.input(VIDEO_OUTPUT_FILE)

   input_audio = ffmpeg.input(AUDIO_OUTPUT_FILE)

   ffmpeg.output(input_video, input_audio, FINAL_OUTPUT_FILE, vcodec='libx264', acodec='aac', strict='experimental').run()

   print(f"Merged file saved as {FINAL_OUTPUT_FILE}")



if __name__ == "__main__":

   audio_thread = threading.Thread(target=record_audio)

   video_thread = threading.Thread(target=record_video)



   # Start threads

   audio_thread.start()

   video_thread.start()



   try:

    while not stop_recording_event.is_set():

      # Wait for user input to stop the recording

      user_input = input("Press 'q' and Enter to stop: ").strip().lower()

      if user_input == 'q':

           stop_recording_event.set()

   except KeyboardInterrupt:

    stop_recording_event.set()



   audio_thread.join()

   video_thread.join()



   # Merge audio and video

   # merge_audio_video()



   # Clean up temporary files

   # os.remove(AUDIO_OUTPUT_FILE)

   # os.remove(VIDEO_OUTPUT_FILE)



   print("complete.")FILE_SENTft.py:2707