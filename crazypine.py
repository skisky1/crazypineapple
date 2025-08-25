#crazy pineapple simulator

#non stud
#3 hole cards dealt
#pre flop->flop->discard hole card->turn->river->showdown
#//@lukecernogorsky


deck = {}
decksize = 0
"""def shuffledeck(decksize):
    #default single deck
    for x in decksize:
        if decksize % 12
"""

#lame populator(s)

def addSpades():
    decksize = 0
    for i in range(len(deck), len(deck) + 13):
        decksize += 1
        if(i == 0):
            deck[i] = 'As'
        elif(i == 11):
            deck[i] = 'Js'
        elif(i == 12):
            deck[i] = 'Qs'
        elif(i == 13):
            deck[i] = 'Ks'
        else:
            deck[i] = str(i) + 's'

def addHearts():
    decksize = 0
    for i in range(len(deck), len(deck) + 13):
        decksize += 1
        if(i == 0):
            deck[i] = 'Ah'
        elif(i == 11):
            deck[i] = 'Jh'
        elif(i == 12):
            deck[i] = 'Qh'
        elif(i == 13):
            deck[i] = 'Kh'
        else:
            deck[i] = str(i) + 'h'

def addClubs():
    decksize = 0
    for i in range(len(deck), len(deck) + 13):
        decksize += 1
        if(i == 0):
            deck[i] = 'Ac'
        elif(i == 11):
            deck[i] = 'Jc'
        elif(i == 12):
            deck[i] = 'Qc'
        elif(i == 13):
            deck[i] = 'Kc'
        else:
            deck[i] = str(i) + 'c'

def addDiamonds():
    decksize = 0
    for i in range(len(deck), len(deck) + 13):
        decksize += 1
        if(i == 0):
            deck[i] = 'Ad'
        elif(i == 11):
            deck[i] = 'Jd'
        elif(i == 12):
            deck[i] = 'Qd'
        elif(i == 13):
            deck[i] = 'Kd'
        else:
            deck[i] = str(i) + 'd'                

def main():
    addSpades()
    addHearts()
    addClubs()
    addDiamonds()
    print(deck[0])
    print(deck[1])
    print(len(deck))


if __name__ == "__main__":
    main()

