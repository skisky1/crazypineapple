#wtf this is probably easier

#modulo ftw

import random

deck = [] #LMAO deck != {}
hands = []
board = []
#decksize = 0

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
        deck.insert(val, 'A' + suite)
    elif val % 13 == 11:
        deck.insert(val, 'J' + suite)
    elif val % 13 == 12:
        deck.insert(val, 'Q' + suite)
    elif val % 13 == 0:
        deck.insert(val, 'K' + suite)
    else:
        deck.insert(val, str(val % 13) + suite)
    """     
def flop():
    #random.sample(deck)
    for i in range(0, 3):
        while(True):
            try:
                x = random.randint(0,len(deck))
                if(deck[x] != None):
                    board[i] = deck[x]
                    del deck[x]
                    break
            except ValueError:
                print(deck[x])
        
    print(board)

def turn():
    while(True):
        try:
            x = random.randint(0,len(deck))
            if (deck[x] != None):
                board[3] = deck[x]
                del deck[x]
                break
        except ValueError:
            print(deck[x])
    print(board)

def river():
    while(True):
        try:
            x = random.randint(0,len(deck))
            if(deck[x] != None):
                board[4] = deck[x]
                del deck[x]
                break
        except ValueError:
            print(deck[x])
    print(board)

def dealhands(players):
    temphand = {}
    for i in range(0, 3):
        while(True):
            try:
                x = random.randint(0, len(deck))
                if(deck[x]):
                    temphand[i] = deck[x]
                    del deck[x]
                    break
            except ValueError:
                print(deck[x])
    
        hands[i] = temphand
    print(hands[players])
    """

def dealhands(players):
    temphand = []
    for i in range(0, players):
        for x in range(0, 3):
            temphand.append(deck[x])
            print(temphand[x] + " ", end='')
            deck.pop(x)
        hands.append(temphand)
        print("--end hand--")
        temphand = []

def dealflop():
    for i in range(0, 3):
        board.append(deck[i])
        deck.pop(i)
    print(board)

def dealturn():
    board.append(deck[0])
    deck.pop(0)
    print(board)

def dealriver():
    board.append(deck[0])
    deck.pop(0)
    print(board)


def discardprompt():
    #specific to crazy pineapple
    #post-flop players discard mandatory one-hole card from their hand
    """for i in range(0, len(hands)):
        for x in range(0, 3):
            print(hands[i][x], end='')
        print("----") """
    handcount = len(hands)
    while(True):
        for i in range(0, len(hands)):
            discard = input("type which card to discard before river/turn ") 
            for y in range(0, 2):
                if discard == hands[i][y]:
                    hands[i].pop(y)
                    #break
                    handcount = handcount - 1
                    if handcount <= 0:
                        return False
                    #disgusting problems require disgusting solutions
                    
                
                    

    print("----")

def main():
    gendeck()
    random.shuffle(deck)
    dealhands(2)
    print(hands)
    dealflop()
    discardprompt()
    dealriver()
    dealturn()
    
    #AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

    """dealhands(0)
    

    print(" ---- ")
    flop()
    print(" ---- ")
    turn()
    print(" ---- ")
    river()"""
    


if __name__ == "__main__":
    main()

#HA