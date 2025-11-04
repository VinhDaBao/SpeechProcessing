import struct
import sys


f = open("trial.wav", mode = 'rb')
Id = f.read(4)
print("%c%c%c%c" % (Id[0], Id[1], Id[2], Id[3]))

fileSize = f.read(4)
print(int.from_bytes(fileSize, byteorder='little'))


fileDescription = f.read(4)
print("%c%c%c%c" % (fileDescription[0], fileDescription[1], fileDescription[2], fileDescription[3]))

fmt = f.read(4)
print("%c%c%c%c" % (fmt[0], fmt[1], fmt[2], fmt[3]))

sizeOfWAVESection = f.read(4)
print(int.from_bytes(sizeOfWAVESection, byteorder='little'))


wavTypeFormat = f.read(2)
print(int.from_bytes(wavTypeFormat, byteorder='little'))

momoStereoFlag = f.read(2)
print(int.from_bytes(momoStereoFlag, byteorder='little'))

sampleFrequency = f.read(4)
print("Frequence",int.from_bytes(sampleFrequency, byteorder='little'))

bytePerSecond = f.read(4)
print("Byte per Second",int.from_bytes(bytePerSecond, byteorder='little'))

blockAlign = f.read(2)
print("Byte per Block",int.from_bytes(blockAlign, byteorder='little'))

bitPerSample = f.read(2)
print("Bit per Sample", int.from_bytes(bitPerSample, byteorder='little'))

dataDescription = f.read(4)
print("%c%c%c%c" % (dataDescription[0], dataDescription[1], dataDescription[2], dataDescription[3]))

dataSize = f.read(4)
print(int.from_bytes(dataSize, byteorder='little'))



f.close()