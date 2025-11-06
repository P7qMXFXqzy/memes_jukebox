from os import listdir, environ
from time import sleep
import keyboard
environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"
from pygame import mixer, sndarray


class AudioPlayer:

    def __init__(self):
        mixer.init()

    def load_audios(self):
        return listdir(".\\audios\\")
    
    def play_audio(self, chosen_file):
        full_path = (".\\audios\\" + chosen_file)
        mixer.music.load(full_path)
        mixer.music.play()
        while mixer.music.get_busy():
            if(keyboard.is_pressed('ctrl') == True and keyboard.is_pressed('.') == True): 
                break
        mixer.music.unload()
    
    def set_volume(self, volume):
        mixer.music.set_volume(volume)

    def play_pause_or_reset(self, paused):
        file_path = ".\\sys\\"
        if (paused == True): file_path = (file_path + "pause.mp3")
        else: file_path = (file_path + "resume.mp3")
        mixer.music.load(file_path)
        mixer.music.play()
        while mixer.music.get_busy():
            mixer.music.get_busy()
            sleep(0.0001)
        mixer.music.unload()