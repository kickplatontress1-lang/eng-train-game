import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

duration = 5
sample_rate = 44100

while True:
    diff = input("Выберите сложность: easy, medium, hard: ")
    words_by_level = {
        "easy": ["кот", "собака", "яблоко", "молоко", "солнце", "человек", "вода", "лава", "огонь", "красный"],
        "medium": ["банан", "школа", "друг", "окно", "жёлтый", "брат", "сестра", "работа", "груша", "очки"],
        "hard": ["технология", "университет", "информация", "произношение", "воображение", "очередь", "окружение", "холодильник", "микроволновка", "телевизор"]
    }
    att = 1
    points = 0
    while True:
        word = random.choice(words_by_level[diff])
        print("Ваше слово:", word)
        print("Попытка", att, "/3:")
        print("Баллы:", points)
        print("Говори (осталось 5 секунд)...")
        recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16")
        sd.wait()

        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audio, language="en-US")
            print("Ты сказал:", text.lower())
        except sr.UnknownValueError:
            print("Не удалось распознать речь.")
        except sr.RequestError as e:
            print(f"Ошибка сервиса: {e}")

        translator = Translator()
        translated = translator.translate(word, dest="en")
        if translated.text.lower() == text:
            points = points + 5
            print("Правильно! +5 баллов")
        else:
            print("Неправильно! Слово:", translated.text.lower())
            if att == 3:
                print("GAME OVER! У вас закончились попытки!")
                break
            else:
                att = att + 1
