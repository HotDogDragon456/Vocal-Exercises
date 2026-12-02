# stupidly simple, all the heavy lifting is in exercises.py
# credit to Breathworks Speech Therapy for teaching me how to improve and strengthen my voice, 
# and providing the word list from 'varying_intonation' and 'm_words_warmup'
# note for later: is there a way to stop spam entering on the input() from going through when on a time.sleep?
import random
import shutil
import time
from exercises import newsarticle, singing, wouldurather, meditation, warmup, loading_animation, clear_terminal

cols, rows = shutil.get_terminal_size()
welcome_message = "Welcome to Ember's Voice Trainer!"

print(f"{welcome_message:-^{cols}}")
time.sleep(3)
clear_terminal()
loading_animation("Loading Warm-Up.")
warmup()

func_list = [newsarticle, singing, wouldurather, meditation]
random.shuffle(func_list)
for index in range(len(func_list)):
    func_list[index]()

print("You did it! Full lesson completed!")
time.sleep(3)
print("See you next time.\n:3")