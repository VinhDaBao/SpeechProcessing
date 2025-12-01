import tkinter as tk
from tkinter import messagebox as msb
from matplotlib import pyplot as plt
import sounddevice as sd
from tkinter import *
from tkinter import ttk
import queue
import soundfile as sf
import threading
import numpy as np
import tkinter.filedialog as fd

class App(tk.Tk):
    def	__init__(self):
        super().__init__()
   
        # Create a queue to contain the audio data
        self.q = queue.Queue()
        # Declare variables and initialise them
        self.recording = False
        self.file_exists = False
        self.index = 0
        data, samplerate = sf.read('trial.wav')

        self.data = data
        self.skip = False
        self.title("Speech Recording")
        self.cvs_figure = tk.Canvas(self, width= 600, height= 500, relief=tk.SUNKEN,border= 1)
        self.cvs_figure.grid(row=0,rowspan=2, column= 0, padx= 5, pady= 5, sticky="nsew")

        btn_frame = tk.LabelFrame(self)
        btn_frame.grid(row=0, column=1, padx=5, pady=6, sticky="n")

        btn_open = tk.Button(btn_frame,width= 12, height= 2, text="Open", font=("Arial", 10), command=self.btn_open_click)

        btn_record = tk.Button(btn_frame,width= 12, height= 2, text="Record",font=("Arial", 10),command=lambda m=1:self.threading_rec(m))

        btn_stop = tk.Button(btn_frame,width= 12, height= 2, text="Stop", font=("Arial", 10),command=lambda m=2:self.threading_rec(m))

        btn_play = tk.Button(btn_frame,width= 12, height= 2, text="Play", font=("Arial", 10), command=lambda m=3:self.threading_rec(m)) 

        btn_cut = tk.Button(btn_frame,width= 12, height= 2, text="Cut", font=("Arial", 10), command=self.btn_cut_click)

        btn_open.pack(padx=5, pady=5)
        btn_record.pack(padx=5, pady=5)
        btn_stop.pack(padx=5, pady=5)
        btn_play.pack(padx=5, pady=5)
        btn_cut.pack(padx=5, pady=5)

        btn_frame_lower = tk.LabelFrame(self)
        btn_frame_lower.grid(row=1, column=1, padx=5, pady=5, sticky="s")
        self.factor_zoom= tk.StringVar()
        
        
        btn_zoom = tk.Button(btn_frame_lower,width= 12, height= 2, text="Zoom", font=("Arial", 10), command=self.zoom_recording) 

        self.cbb_zoom = ttk.Combobox(btn_frame_lower,width= 12,values=[str(i) for i in range(1,6)], height= 2,textvariable= self.factor_zoom, font=("Arial", 10), state="readonly", justify= "center")
        self.cbb_zoom.current(0)
        self.cbb_zoom.bind("<<ComboboxSelected>>", self.factor_zoom_changed)

        btn_skip = tk.Button(btn_frame_lower,width= 12, height= 2, text="Skip", font=("Arial", 10), command=self.skip_click)
        btn_next = tk.Button(btn_frame_lower,width= 12, height= 2, text="Next", font=("Arial", 10), command=self.next_recording)

        btn_prev = tk.Button(btn_frame_lower,width= 12, height= 2, text="Prev", font=("Arial", 10), command=self.prev_recording)
        
        btn_skip.pack(padx=5, pady=5)
        self.cbb_zoom.pack(padx=5, pady=5)
        btn_next.pack(padx=5, pady=5)
        btn_prev.pack(padx=5, pady=5)




        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1) 
    def btn_cut_click(self):
        data_mix_1 = self.data[20 * 600:32 * 600]
        n = len(data_mix_1)
        s = ''
        for i in range(0, n):
            s = s + "%.6f\n" % data_mix_1[i]
        f = open("mix_01.txt", "wt")
        f.write(s)
        f.close()
        
        data_mix_2 = self.data[42 * 600:54 * 600]
        n = len(data_mix_2)
        s = ''
        for i in range(0, n):
            s = s + "%.6f\n" % data_mix_2[i]
        f = open("mix_02.txt", "wt")
        f.write(s)
        f.close()
        
        index = 20
        batDau = index * 600  # 600px
        ketThuc = (index + 1) * 600
        data_temp = self.data[batDau:ketThuc]
        self.cvs_figure.delete(tk.ALL)
        yc = 150 # Điểm gốc tung độ ở giữa canvas
        for x in range(0, 599):
            a1 = int(data_temp[x])            
            y1 = int((a1 + 32768)*300/65535) - 150 #y = (x + 32768)*300//65535 - 150         
            a2 = int(data_temp[(x+1)])# i+1 mẫu kế bên        
            y2 = int((a2 + 32768)*300/65535) - 150            
            self.cvs_figure.create_line(x, yc - y1, x+1, yc - y2, fill="green")
    def btn_open_click(self):
        filetypes = (("Wave files", "*.wav"),)
        filename = fd.askopenfilename(title="Open file",
        initialdir="/", filetypes=filetypes)
        if(filename):
            self.data, self.samplerate = sf.read(filename)
            self.file_exists = True
            self.cvs_figure.delete("all")

            step = len(self.data) // self.cvs_figure.winfo_width()
            self.cbb_zoom["values"] = [str(i) for i in range(1,step +1)]
            if len(self.data.shape) > 1 and self.data.shape[1] == 2:
                 self.data = self.data[:, 0] 
            points = self.data[::step]
            mid_y = self.cvs_figure.winfo_height() // 2 
            scale_y = mid_y * 0.9
            for i in range(len(points) - 1):
                x1 = i
                y1 = mid_y - points[i] * scale_y
                x2 = i + 1
                y2 = mid_y - points[i + 1] * scale_y
                self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")
        

    def factor_zoom_changed(self, event):
        factor_zoom = self.factor_zoom.get()
        self.index = -1
        print('factor_zoom ', factor_zoom)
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
            self.factor_zoom_changed(None)
            data, samplerate = sf.read('trial.wav')
            self.cvs_figure.delete("all")

            step = len(data) // self.cvs_figure.winfo_width()
            self.cbb_zoom["values"] = [str(i) for i in range(1,step +1)]

            points = data[::step]
            mid_y = self.cvs_figure.winfo_height() // 2 
            scale_y = mid_y * 0.9
            for i in range(len(points) - 1):
                x1 = i
                y1 = mid_y - points[i] * scale_y
                x2 = i + 1
                y2 = mid_y - points[i + 1] * scale_y
                self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")


        elif x == 3:
            #To play a recording, it must exist.
            if self.file_exists:
                #Read the recording if it exists and play it
                sd.play(self.data, self.samplerate)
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

    def zoom_recording(self):
        msb.showinfo("Info", "Viewing recording...")
        # Add your view recording logic here
        self.cvs_figure.delete("all")

        points = self.data[self.index*self.cvs_figure.winfo_width(): (self.index + 1)*self.cvs_figure.winfo_width()]
        mid_y = self.cvs_figure.winfo_height() // 2 
        scale_y = mid_y * 0.9
        for i in range(0, self.cvs_figure.winfo_width() - 1):
            x1 = i
            y1 = mid_y - points[i] * scale_y
            x2 = i + 1
            y2 = mid_y - points[i + 1] * scale_y
            self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")
    def skip_click(self):
        data_temp = self.data[::int(self.factor_zoom.get())]

        count =  len([x for x in data_temp[self.index*self.cvs_figure.winfo_width(): (self.index + 1)*self.cvs_figure.winfo_width()] if( abs(x * (self.cvs_figure.winfo_height() // 2))  > 0.025)])

        while count < (self.cvs_figure.winfo_width() // 3) and self.skip==False:
            self.index +=1
            count =  len([x for x in data_temp[self.index*self.cvs_figure.winfo_width(): (self.index + 1)*self.cvs_figure.winfo_width()] if( abs(x * (self.cvs_figure.winfo_height() // 2))  > 0.025 )] )
        self.cvs_figure.delete("all")
        points = data_temp[self.index*self.cvs_figure.winfo_width(): (self.index + 1)*self.cvs_figure.winfo_width()]
        mid_y = self.cvs_figure.winfo_height() // 2 
        scale_y = mid_y * 0.9
        for i in range(0, self.cvs_figure.winfo_width() - 1):
            x1 = i
            y1 = mid_y - points[i] * scale_y
            x2 = i + 1
            y2 = mid_y - points[i + 1] * scale_y
            self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue") 
    def next_recording(self):
        data_temp = self.data[::int(self.factor_zoom.get())]
        if self.index < (len(self.data) // self.cvs_figure.winfo_width()) -1:
            self.index +=1
        print(self.index)
        self.cvs_figure.delete("all")
        points = data_temp[self.index*self.cvs_figure.winfo_width(): (self.index + 1)*self.cvs_figure.winfo_width()]
        mid_y = self.cvs_figure.winfo_height() // 2 
        scale_y = mid_y * 0.9
        for i in range(0, self.cvs_figure.winfo_width() - 1):
            x1 = i
            y1 = mid_y - points[i] * scale_y
            x2 = i + 1
            y2 = mid_y - points[i + 1] * scale_y
            self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")    
    def prev_recording(self):
        if self.index > 0:
            self.index -= 1
        self.cvs_figure.delete("all")
        data_temp = self.data[:: int(self.factor_zoom.get())]
        points = data_temp[self.index*self.cvs_figure.winfo_width(): (self.index + 1)*self.cvs_figure.winfo_width()]
        mid_y = self.cvs_figure.winfo_height() // 2
        scale_y = mid_y * 0.9
        for i in range(0, self.cvs_figure.winfo_width() - 1):
            x1 = i
            y1 = mid_y - points[i] * scale_y
            x2 = i + 1
            y2 = mid_y - points[i + 1] * scale_y
            self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")

if	__name__ ==	"__main__":
    app	=App()
    app.mainloop()