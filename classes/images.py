from os import listdir
import cv2
from pyautogui import size as screen_size
from random import randrange
#from time import sleep

class ImagesViewer:

    max_resolution_x = None
    max_resolution_y = None

    def __init__(self):
        self.max_resolution_x,  self.max_resolution_y = screen_size()

    def load_images(self):
        return listdir(".\\images\\")
    
    def show_image(self, file_name, random_pos):
        full_path = (".\\images\\" + file_name)
        loaded_file = cv2.imread(full_path)
        
        cv2.imshow('', loaded_file)
        if (random_pos == True):
            pos_x = randrange(0, self.max_resolution_x)
            pos_y = randrange(0, self.max_resolution_y)
            cv2.moveWindow("", pos_x, pos_y)
        cv2.setWindowProperty("", cv2.WND_PROP_TOPMOST, 1)
        cv2.waitKey(1)
    
    def destroy_window(self):
        cv2.destroyAllWindows()