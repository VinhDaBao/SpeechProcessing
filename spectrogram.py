import tkinter as tk
import tkinter.filedialog as fd
import soundfile as sf
import numpy as np
import matplotlib.pyplot as plt

class App(tk.Tk):
    def	__init__(self):
        super().__init__()
        self.title("Fourier GUI")
        self.data = None
        
        self.cvs_figure = tk.Canvas(self, width=600, height=600, relief=tk.SUNKEN, border=1)  
            
        lblf_upper = tk.LabelFrame(self)
        btn_open = tk.Button(lblf_upper, text ="Open", width = 8, command=self.btn_open_click)
        btn_cut = tk.Button(lblf_upper, text="Cut", width=8, command=self.btn_cut_click)
        btn_spectrogram = tk.Button(lblf_upper, text="Spectrum", width=8, command=self.btn_spectrogram_click)
        btn_open.grid(row=0, padx =5, pady=5)
        btn_cut.grid(row=1, padx=5, pady=5)
        btn_spectrogram.grid(row=2, padx=5, pady=5)

        self.cvs_figure.grid(row=0, column=0, rowspan=2, padx=5, pady=5)# rowspan=2: cvs_figure sẽ được đặt bắt đầu ở hàng 0, cột 0 và chiếm luôn 2 hàng liền kề (hàng 0 và hàng 1).
        lblf_upper.grid(row=0, column=1, padx=5, pady=6, sticky=tk.N)# sticky N: dán lên phía bắc 
            
    def btn_open_click(self):
        filetypes = (("Wave files", "*.wav"),)
        filename = fd.askopenfilename(title="Open file",
        initialdir="/", filetypes=filetypes)
        if(filename):
            self.data, self.samplerate = sf.read(filename)
            self.file_exists = True
            self.cvs_figure.delete("all")

            step = len(self.data) // self.cvs_figure.winfo_width()
            if len(self.data.shape) > 1 and self.data.shape[1] == 2:
                 self.data = self.data[:, 0] 
            points = self.data[::step]
            mid_y = self.cvs_figure.winfo_height() *3 // 4
            scale_y = mid_y * 0.9
            for i in range(len(points) - 1):
                x1 = i
                y1 = mid_y - points[i] * scale_y
                x2 = i + 1
                y2 = mid_y - points[i + 1] * scale_y
                self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")
            
    def btn_cut_click(self):
        index_batDau = 45
        #index = 30 #chọn đoạn cắt thứ 30 -> đoạn đột biến (biên độ thay đổi rõ rệt)
        batDau = index_batDau * 600  # 600Hz
        index_ketThuc = 60
        ketThuc = (index_ketThuc + 1) * 600
        data_temp = self.data[batDau:ketThuc]
        step = len(data_temp) // self.cvs_figure.winfo_width()
        points = data_temp[::step]
        mid_y = self.cvs_figure.winfo_height() // 2 
        scale_y = mid_y * 0.9
        self.cvs_figure.delete("all")
        pad_zero = np.zeros((112,), dtype=data_temp.dtype)
        for i in range(len(points) - 1):
            a = step * i
            b = step * i + 400
            frame = data_temp[a:b]
            Y = np.hstack(( frame, pad_zero))
            S = np.fft.fft(Y,512)
            S = np.sqrt(S.real**2 + S.imag**2)  # Biên độ phổ
            x1 = i
            y1 = mid_y - points[i] * scale_y
            x2 = i + 1
            y2 = mid_y - points[i + 1] * scale_y
            self.cvs_figure.create_line(x1, y1, x2, y2, fill="blue")  
        
            
    def btn_spectrogram_click(self):
        index_batDau = 45
        #index = 30 #chọn đoạn cắt thứ 30 -> đoạn đột biến (biên độ thay đổi rõ rệt)
        batDau = index_batDau * 600  # 600Hz
        index_ketThuc = 60
        ketThuc = (index_ketThuc + 1) * 600
        data_temp = self.data[batDau:ketThuc]
        step = len(data_temp) // self.cvs_figure.winfo_width()
        points = data_temp[::step]
        mid_y = self.cvs_figure.winfo_height() * 1 // 4
        scale_y = mid_y * 0.9
        pad_zero = np.zeros((112,), dtype='float32')
        fft_size = 512
        frame_size = 400
        for i in range(len(points) - 1):
            a = step * i
            b = step * i + 400
            frame = data_temp[a:b]
            y = np.hstack(( frame, pad_zero))
            Y = np.fft.fft(y,512)
            scale = 1
            S = scale *np.sqrt(Y.real**2 + Y.imag**2)  # Biên độ phổ
            S = np.clip(S,0.001,400)
            S = 20 * np.log10(S + 1e-6)  

            S_min, S_max = np.min(S), np.max(S)
            Dark = ((S - S_min) / (S_max - S_min) * 255).astype(np.uint8)

            for j in range(257):
                gray = '#%02x%02x%02x' % (Dark[j] , Dark[j], Dark[j])
                self.cvs_figure.create_line(i, 300 - j, i+1, 300 - j + 1, fill=gray)

        
            
    def btn_spectrum_pre_emphasis_click(self):
        # no voice
        index = 23
        # index = 30 #chọn đoạn cắt thứ 30 -> đoạn đột biến (biên độ thay đổi rõ rệt)
        batDau = index * 600  # 600Hz
        ketThuc = (index + 1) * 600 # bat dau + 600
        x = self.data[batDau:ketThuc]
        N = 16000 # N = len(x)
        x = x / 32768  # Chuẩn hóa biên độ về [-1, 1] -> 32768 là giá trị biên độ lớn nhất của tín hiệu 16-bit
        x = x.astype(np.float32)
        L = len(x)
        y = np.zeros((L,), dtype=np.float32)
        a = 0.98
        for i in range(1, L):
            if i == 0:
                y[i] = x[i] - a*x[i]
            else:
                y[i] = x[i] - a*x[i-1]
            
        
        Y = np.fft.fft(y, N)  # Phép biến đổi Fourier nhanh (FFT)
        S = np.sqrt(Y.real**2 + Y.imag**2)  # Biên độ phổ
        S = 20*np.log10(S)  # Chuyển đổi sang thang dB: db = 20 * log10(K), K = amplitude, + 1 lấy số liệu dương; 20: độ khuyech đại - optional
        S = S[:N//2+1] # lấy phần đối xứng của S
        print('S =', S)
        plt.plot(S)
        plt.show()
        
    

if __name__	==	"__main__":
    app	= App()
    app.mainloop()
    