def warmup():
    #the mmmmmm list goes here
    #maybe it's not timed? just hit enter when done?
    #maybe goes through m words in-console?
    reader = open("m_words_warmup", "r")
    line = reader.readline()
    while line:
        print(line)
        input()
    print("Warm-up!")
    return

def newsarticle():
    #would be cool if u could click on link in console
    print("read from a news article \n https://www.goodnewsnetwork.org/")
    return

def wouldurather():
    #same as above
    print("read a few wouldurather questions \n https://wouldurather.io/")
    return

def singing():
    #maybe picks from a seperate file with a list of songs?
    print("singing!")
    return

def goodvibes():
    #makes a list of strings from positivity
    #pulls random choice from list
    print("PoSiTivItY")
    return