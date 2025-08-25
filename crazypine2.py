#wtf this is probably easier

#modulo ftw


deck = {}
decksize = 0

def gendeck():
    for i in range(1, 53):
        if i / 13 < 1:
            deck[i] = str(i % 13) + 's'
        elif i / 13 < 2:
            deck[i] = str(i % 13) + 'h'
        elif i / 13 < 3:
            deck[i] = str(i % 13) + 'c'
        elif i / 13 <= 4:
            deck[i] = str(i % 13) + 'd'
        
def main():
    gendeck()
    print(deck[14])


if __name__ == "__main__":
    main()

#HA