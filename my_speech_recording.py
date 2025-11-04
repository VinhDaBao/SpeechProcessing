import tkinter as tk
from tkinter import messagebox as msb
from matplotlib import pyplot as plt
import sounddevice as sd
from tkinter import *
import queue
import soundfile as sf
import threading
import numpy as np
class App(tk.Tk):
    def	__init__(self):
        super().__init__()
   
        # Create a queue to contain the audio data
        self.q = queue.Queue()
        # Declare variables and initialise them
        self.recording = False
        self.file_exists = False


        self.title("Speech Recording")
        self.cvs_figure = tk.Canvas(self, width= 600, height= 500, relief=tk.SUNKEN,border= 1)
        self.cvs_figure.grid(row=0,rowspan=2, column= 0, padx= 5, pady= 5, sticky="nsew")

        btn_frame = tk.LabelFrame(self)
        btn_frame.grid(row=0, column=1, padx=5, pady=6, sticky="n")

        btn_record = tk.Button(btn_frame,width= 12, height= 2, text="Record",font=("Arial", 10),command=lambda m=1:self.threading_rec(m))

        btn_stop = tk.Button(btn_frame,width= 12, height= 2, text="Stop", font=("Arial", 10),command=lambda m=2:self.threading_rec(m))

        btn_play = tk.Button(btn_frame,width= 12, height= 2, text="Play", font=("Arial", 10), command=lambda m=3:self.threading_rec(m)) 

        btn_record.pack(padx=5, pady=5)
        btn_stop.pack(padx=5, pady=5)
        btn_play.pack(padx=5, pady=5)


        btn_frame_lower = tk.LabelFrame(self)
        btn_frame_lower.grid(row=1, column=1, padx=5, pady=5, sticky="s")
        
        btn_view = tk.Button(btn_frame_lower,width= 12, height= 2, text="View", font=("Arial", 10), command=self.view_recording) 
        
        btn_next = tk.Button(btn_frame_lower,width= 12, height= 2, text="Next", font=("Arial", 10), command=self.next_recording)

        btn_prev = tk.Button(btn_frame_lower,width= 12, height= 2, text="Prev", font=("Arial", 10), command=self.prev_recording)
        
        btn_view.pack(padx=5, pady=5)
        btn_next.pack(padx=5, pady=5)
        btn_prev.pack(padx=5, pady=5)



        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1) 

        #Fit data into queue
    def callback(self, indata, frames, time, status):
        self.q.put(indata.copy())

    #Functions to play, stop and record audio
    #The recording is done as a thread to prevent it being the main process
    def threading_rec(self, x):
        if x == 1:
            #If recording is selected, then the thread is activated
            t1=threading.Thread(target= self.record_audio, daemon=True)
            t1.start()
        elif x == 2:
            #To stop, set the flag to false
        
            self.recording = False
            msb.showinfo(title="Recording Speech", message="Recording finished")
            data, samplerate = sf.read('trial.wav')
            self.cvs_figure.delete("all")

            step = len(data) // self.cvs_figure.winfo_width()
            points = data[::step]
            mid_y = self.cvs_figure.winfo_height() // 2 
            scale_y = mid_y * 0.9
            for i in range(len(points) - 1):
                x1 = i
                y1 = mid_y 
                x2 = i 
                y2 = mid_y - points[i] * scale_y
                self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")



            

        elif x == 3:
            #To play a recording, it must exist.
            if self.file_exists:
                #Read the recording if it exists and play it
                data, fs = sf.read("trial.wav", dtype='float32') 
                sd.play(data,fs)
                sd.wait()
            else:
                #Display and error if none is found
                msb.showerror(title="Recording Speech", message="Record something to play", icon="error")
    def record_audio(self):
        #Set to True to record
        self.recording= True
        self.file_exists = False
        #Create a file to save the audio
        msb.showinfo(title="Recording Speech", message="Recording Audio. Speak into the mic",icon="info")
        with sf.SoundFile("trial.wav", mode='w', samplerate=44100,
                            channels=1, subtype='PCM_16', format='WAV') as file:
        #Create an input stream to record audio without a preset time
                with sd.InputStream(samplerate=44100, channels=1, callback=self.callback):
                    while self.recording == True:
                        #Set the variable to True to allow playing the audio later
                        self.file_exists =True
                        #write into file
                        file.write(self.q.get())

    def record_speech(self):
        msb.showinfo("Info", "Recording started...")
        # Add your recording logic here
    def stop_recording(self):
        msb.showinfo("Info", "Recording stopped.")
        # Add your stop recording logic here
    def play_recording(self):
        msb.showinfo("Info", "Playing recording...")
        # Add your play recording logic here

    def view_recording(self):
        msb.showinfo("Info", "Viewing recording...")
        # Add your view recording logic here

    def next_recording(self):
        msb.showinfo("Info", "Next recording...")
        # Add your next recording logic here
    
    def prev_recording(self):
        msb.showinfo("Info", "Previous recording...")
        # Add your previous recording logic here
                    
if	__name__ ==	"__main__":
    app	=App()
    app.mainloop()