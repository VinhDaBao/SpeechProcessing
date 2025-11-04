import soundfile as sf

data, samplerate = sf.read('trial.wav') #212432
print("Sample Rate:", samplerate)
print("Audio Data shape:", data.shape)
print("First 10 samples:", data[:10])
