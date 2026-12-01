#runs warm-up with a sleep during and ater for a short break
#adds functions to a lsit and randomizes that?
#runs some positivity messages maybe from a seperate file
import random
import exercises


exercises.warmup()
#plays the warmup



func_list = [exercises.newsarticle(), exercises.singing(), exercises.wouldurather()]
func_picker = random.choice(func_list)
print("You're all wamred up now, queen")