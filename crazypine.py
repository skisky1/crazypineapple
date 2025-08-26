#wtf this is probably easier

#modulo ftw

import random

deck = {}
hands = {}
board = {}
decksize = 0

def gendeck():
    for i in range(1, 53):
        if i / 13 <= 1:
            addrank(i,'s')
        elif 1 < i / 13 <= 2:
            addrank(i,'h')
        elif 2 < i / 13 <= 3:
            addrank(i,'c')
        elif 3 < i / 13 <= 4:
            addrank(i,'d')
        

def addrank(val, suite):
    # i % 13 == 1 -> ACE
    # i % 13 == 11 -> JACK
    # i % 13 == 12 -> QUEEN
    # i % 13 == 0 -> KING 
    # why am I shouting?
    if val % 13 == 1:
        deck[val] = 'A' + suite
    elif val % 13 == 11:
        deck[val] = 'J' + suite
    elif val % 13 == 12:
        deck[val] = 'Q' + suite
    elif val % 13 == 0:
        deck[val] = 'K' + suite
    else:
        deck[val] = str(val % 13) + suite

def flop():
    #random.sample(deck)
    for i in range(0, 3):
        while(True):
            try:
                x = random.randint(0,len(deck))
                board[i] = deck[x]
                del deck[x]
                break
            except ValueError:
                pass
        
    print(board)

def turn():
    while(True):
        try:
            x = random.randint(0,len(deck))
            board[3] = deck[x]
            del deck[x]
            break
        except ValueError:
            pass
    print(board)

def river():
    while(True):
        try:
            x = random.randint(0,len(deck))
            board[4] = deck[x]
            del deck[x]
            break
        except ValueError:
            pass
    print(board)

def main():
    gendeck()
    print(" ---- ")
    flop()
    print(" ---- ")
    turn()
    print(" ---- ")
    river()


if __name__ == "__main__":
    main()

#HA