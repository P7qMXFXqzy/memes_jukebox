from random import randrange
from time import sleep


import keyboard

class Configurations_Class():

    def read_configurations(self):
        content = ""
        config_values = []
        with open('.\\config.txt') as file:
                content = [line.rstrip() for line in file]
                
        for x in range(0, len(content)):
            config_values.append(content[x].split('= ')[1])
        return config_values
    
    def select_random(self, selected_array, array_size):
         random_index = randrange(0, array_size)
         return selected_array[random_index]

    def sleep_with_break(self, max_seconds):
        max_seconds = max_seconds * 1000
        broken = False
        counter = 0
        while (counter < max_seconds):
            sleep(0.0001)
            if(keyboard.is_pressed('ctrl') == True and keyboard.is_pressed(';') == True): 
                broken = True
                break
            elif(keyboard.is_pressed('ctrl') == True and keyboard.is_pressed('.') == True): break #skip to next meme instead of pausing.
            counter += 0.8
        return broken