import time
import random
import os

def warmup():
    #Prints instructions
    #Pulls info from 'm_words_warmup' and puts it in a list to randomize
    #Prints each shuffled list item
    #Does the same thing again as above with the 'varying_intonation' file
    #Unskippable becuz warmup :3
    with open("m_words_warmup", "r") as m_words:
        lines = m_words.read().splitlines()
        random.shuffle(lines)
        print("First up: M-words!")
        print("Open up your pitch tracker and say each word.")
        print("However, don't worry about pitch as this is more of a resonance exercise. :)")
        input('\n\nPress enter to continue.')
        for index in range(len(lines)):
            clear_terminal()
            print(lines[index])
            input("\n\nPress enter to continue.")
        goodvibes()
    with open("varying_intonation", "r") as vary_int:
        lines = vary_int.read().splitlines()
        random.shuffle(lines)
        clear_terminal()
        print("Next up is words/phrases with varying intonation!")
        print("Say each word/phrase with exaggerated, varying pitch.")
        print("eg: starting low and ending high, or vice-versa.")
        input("Press enter to continue.")
        for index in range(len(lines)):
            clear_terminal()
            print(lines[index])
            input("\n\nPress enter to continue.")
        goodvibes()
    clear_terminal()
    print("And there you go! Your vocal chords should be nice and warm. :3")
    time.sleep(2)
    print("Next up we have the bulk of this material, the CORE LESSONS!")
    time.sleep(2)
    print("Each of these will take 5 minutes each to complete and you will have the option to skip them.")
    time.sleep(4)
    input("Ready?\nPress enter to continue.")
    loading_animation("Loading Core Lessons.")
    return

def newsarticle():
    # core lesson
    # prints out instructions and asks if user wants to skip with a 'skip' input
    clear_terminal()
    print("Read from a news article, using your pitch tracker and resonance:\n\nhttps://www.goodnewsnetwork.org/")
    print("(Hold Ctrl and press left-click on the link to open it.)")
    user_selection = input("Press enter once you have your article picked out, or type 'skip' to skip this lesson.\n")
    user_selection = user_selection.lower()
    if user_selection == 'skip':
        loading_animation("Skipping this lesson.")
    else:    
        remaining = 300
        while (remaining > 0):
                remaining_minutes = remaining // 60
                remaining_seconds = remaining % 60
                print(
                    f"Time remaining {remaining_minutes:02d}:{remaining_seconds:02d}",
                    end="\r",
                    flush=True
                )
                time.sleep(1)
                remaining -= 1
        goodvibes()
        input("Remember to take a break between lessons~\nPress enter to continue.")
    clear_terminal()
    return

def wouldurather():
    # core lesson
    # prints out instructions and asks if user wants to skip with a 'skip' input 
    clear_terminal()
    print("Answer a few would you rather questions here:\n\nhttps://wouldurather.io/")
    print("(Hold Ctrl and press left-click on the link to open it.)")
    user_selection = input("Press enter once you have the website opened up, or type 'skip' to skip this lesson.\n")
    user_selection = user_selection.lower()
    if user_selection == 'skip':
        loading_animation("Skipping this lesson.")
    else:    
        remaining = 300
        while (remaining > 0):
                remaining_minutes = remaining // 60
                remaining_seconds = remaining % 60
                print(
                    f"Time remaining {remaining_minutes:02d}:{remaining_seconds:02d}",
                    end="\r",
                    flush=True
                )
                time.sleep(1)
                remaining -= 1
        goodvibes()
        input("Remember to take a break between lessons~\nPress enter to continue.")
    clear_terminal()
    return

def singing():
    # core lesson
    # prints out instructions and asks if user wants to skip with a 'skip' input
    clear_terminal()
    print("Pick a song, any song! Jam out with it and keep track of your pitch.")
    print("I have a problem of keeping my voice too high, and it's very strenuous... sooooo don't do that!")
    user_selection = input("Press enter once you have spotify/youtube pulled up, or type 'skip' to skip this lesson.\n")
    user_selection = user_selection.lower()
    if user_selection == 'skip':
        loading_animation("Skipping this lesson.")
    else:    
        remaining = 300
        while (remaining > 0):
                remaining_minutes = remaining // 60
                remaining_seconds = remaining % 60
                print(
                    f"Time remaining {remaining_minutes:02d}:{remaining_seconds:02d}",
                    end="\r",
                    flush=True
                )
                time.sleep(1)
                remaining -= 1
        goodvibes()
        input("Remember to take a break between lessons~\nPress enter to continue.")
    clear_terminal()
    return

def meditation():
    # core lesson
    # does a lil countdown for meditation
    loading_animation("Just a few minutes of meditation/massaging your throat.\nRelax.")
    user_selection = input("Press enter to start the relaxation sesh, or type 'skip' to skip this.\n")
    user_selection = user_selection.lower()
    if user_selection == 'skip':
        loading_animation("Skipping this lesson.")
    else:    
        remaining = 300
        while (remaining > 0):
                remaining_minutes = remaining // 60
                remaining_seconds = remaining % 60
                print(
                    f"Time remaining {remaining_minutes:02d}:{remaining_seconds:02d}",
                    end="\r",
                    flush=True
                )
                time.sleep(1)
                remaining -= 1
        goodvibes()
    clear_terminal()
    return

def goodvibes():
    # shuffles the goodvibes.line list if it's the first call
    # increments the list position by one every time
    if (goodvibes.calls == 0):
         random.shuffle(goodvibes.line)
         print(goodvibes.line[goodvibes.calls])
         goodvibes.calls += 1
    else:
        print(goodvibes.line[goodvibes.calls])
        goodvibes.calls += 1
    time.sleep(2)
    return
# defines goodvibes.calls and .line for persistent use so it only opens 'positivity' once
goodvibes.calls = 0
with open ("positivity", "r") as motivation:
    goodvibes.line = motivation.read().splitlines()

def clear_terminal():
     # short and sweet terminal clearer
     os.system('cls' if os.name == 'nt' else 'clear')

def loading_animation(message):
     for _ in range(3):
          clear_terminal()
          print(f"{message}{"." * _}")
          time.sleep(3)
          