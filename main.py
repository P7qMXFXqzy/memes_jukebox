from time import sleep
from classes.configs import Configurations_Class
from classes.audio import AudioPlayer
from classes.images import ImagesViewer
from random import randrange, choice, uniform
import keyboard

configurations = Configurations_Class()
audio = AudioPlayer()
images = ImagesViewer()

loaded_configurations = None
loaded_audios = None
selected_audios = None
loaded_images = None
selected_images = None
counter = None
pause_time = 0
paused = False
show_image = False
hide_image_after_audio = False
random_image_position = None
max_volume = None

def reload_data():
    global loaded_configurations
    global loaded_audios
    global selected_audios
    global loaded_images
    global selected_images
    global counter
    global paused
    global random_image_position
    global max_volume

    loaded_configurations = configurations.read_configurations() #[0] = volume; [1] = use images; [2] = image always visible; [3] = seconds for next play
    loaded_audios = audio.load_audios()
    selected_audios = []
    loaded_images = images.load_images()
    loaded_images.__init__
    selected_images = []
    counter = 0
    max_volume = (float(loaded_configurations[0]))

    audio.set_volume(max_volume)
    if(loaded_configurations[7] == "y"): random_image_position = True
    else: random_image_position = False

while True:
    
    reload_data()

    
    
    while (paused == False) :

            if (loaded_configurations[1] == "y"): show_image = True #always show image
            elif (loaded_configurations[1] == "r"): show_image = choice([True, False]) #randomly decide if will show image or not
            else: show_image = False #Not show image

            if (show_image == True):
                #random location if set to hide image.
                selected_image_file = configurations.select_random(loaded_images, (len(loaded_images)))
                images.show_image(selected_image_file, random_image_position)

            #Play audio (will always play)
            selected_audio_file = configurations.select_random(loaded_audios, (len(loaded_audios)))
            if (loaded_configurations[6] == "y"): #Random volume
                chosen_volume = uniform(0.1, max_volume)
                audio.set_volume(chosen_volume)
            audio.play_audio(selected_audio_file)
            
            #hide image if needed
            if (loaded_configurations[2] == "y" or loaded_configurations[1] == "r"): images.destroy_window()
            
            #Remove image and audio from array if set to not repeat
            if (loaded_configurations[5] == "n"):
                if(show_image == True):
                    loaded_images.remove(selected_image_file)
                    if ((len(loaded_images)) == 0): loaded_images = images.load_images()
                loaded_audios.remove(selected_audio_file)
                if ((len(loaded_audios)) == 0): loaded_audios = audio.load_audios()

            #show message
            counter += 1
            print(("   Played - " + (str(counter))) + "          ", end='\r', flush=True)

            #wait seconds
            if ((int(loaded_configurations[3])) <= 0): pause_time = 0.0001
            else:
                if (loaded_configurations[4] == "y"): pause_time = randrange(0, ((int(loaded_configurations[3])) + 1))
                else: pause_time = (int(loaded_configurations[3]))

            #sleep with pause function
            paused = configurations.sleep_with_break(pause_time)
            if(paused == True): 
                print("   Paused.          ", end='\r', flush=True)
                images.destroy_window()
                audio.play_pause_or_reset(paused)
                break

    if (paused == True):
        sleep(0.0001)
        if(keyboard.is_pressed('ctrl') == True and keyboard.is_pressed(';') == True): 
            paused = False
            print("   Resumed.          ", end='\r', flush=True)
            audio.play_pause_or_reset(paused)