import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr

duration = 5  # segundos de gravação
sample_rate = 44100

print("Fale agora...")
recording = sd.rec(
  int(duration * sample_rate), # o número de amostras a serem registradas
  samplerate=sample_rate,      # taxa de amostras
  channels=1,                  # 1 significa gravação mono
  dtype="int16")               # tipo de dados para as amostras registradas
sd.wait()  # aguardando o término da gravação

wav.write("output.wav", sample_rate, recording)
print("Gravação concluída, estou reconhecendo...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language="pt-BR")
    print("Você disse:", text)
except sr.UnknownValueError:
    print("Não entendi o que você disse.")
except sr.RequestError as e:
    print(f"Erro ao requisitar resultados do serviço de reconhecimento de voz; {e}")