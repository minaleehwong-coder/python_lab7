# PART 1

def vigenere_sq(alpha):
    vinrow = []
    alphalen = len(alpha)

    #build list of lists
    for row in range(0,alphalen):
        vincolumn = []

        #build the row column by column
        for col in range(0,alphalen):
            remainder=(row+col) % alphalen
            vincolumn.append(alpha[remainder])
        #append list to the matrix
        vinrow.append(vincolumn)

    #print header
    print('|   ',end='')
    for row in range(len(alpha)):
        print(f'| {alpha[row]} ',end='')
    print('|')

    for row in range(len(alpha)+1):
        print('|---',end='')
    print('|')

    #print table
    for row in range(0,alphalen):
        printrow=vinrow[row]

        rowname=f"| {printrow[0]} "
        print(rowname,end='')

        for col in range(0,alphalen):
            colname=f"| {printrow[col]} "
            print(colname,end='')
        #print the end of the row
        print('|')

# PART 2

def letter_to_index(letter, alphabet):
    return alphabet.index(letter)

def index_to_letter(index, alphabet):
    return alphabet[index]

def vigenere_index(key_letter, plaintext_letter, alphabet):

    alphalen = len(alphabet)

    key_index=letter_to_index(key_letter, alphabet)
    plaintext_index=letter_to_index(plaintext_letter, alphabet)
    index=(key_index+plaintext_index) % alphalen
    return index

def encrypt_vigenere(key, plaintext, alphabet):
    encrypt_text=[]
    space_count=0

    for i in range(len(plaintext)):
       #check for spaces.
        if plaintext[i]==' ':
            encrypt_text.append(' ')
            space_count+=1
        else:
            key_index=(i-space_count) % len(key)
            encrypt_text.append(alphabet[vigenere_index(key[key_index],plaintext[i],alphabet)])
    return encrypt_text

# PART 3

def undo_vigenere_index(key_letter, cypher_letter, alphabet):
    key_index=letter_to_index(key_letter, alphabet)
    cypher_index=letter_to_index(cypher_letter, alphabet)

    # From README.md
    plaintext_index = (cypher_index - key_index) % len(alphabet)

    return alphabet[plaintext_index]

def decrypt_vigenere(key, cypher_text, alphabet):
    decrypt_text=[]
    space_count=0

    for i in range(len(cypher_text)):
        if cypher_text[i]==' ':
            decrypt_text.append(' ')
            space_count+=1
        else:
            key_index=(i-space_count) % len(key)
            decrypt_text.append(undo_vigenere_index(key[key_index],cypher_text[i], alphabet))
    return decrypt_text

# PART 4

def print_list(textlist):
    print(textlist)
    return textlist

alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
Key = 'DAVINCI'
#Plaintext = 'THE EAGLE HAS LANDED'
global_list=[]

delimiter = ''

#Build menu list of lists
menu_1 = ['1) Encrypt', encrypt_vigenere]
menu_2 = ['2) Decrypt', decrypt_vigenere]
menu_3 = ['3) Dump Encrypted', print_list]
menu_4 = ['4) Exit', exit]
menu_list = [menu_1, menu_2, menu_3, menu_4]

#Part 1
print('Vigenere Square')
vigenere_sq(alphabet)

while True: #loop until exit
    #Menu and selection
    print('\nMenu')
    for menu in menu_list:
        print(menu[0])
    number=input("Enter selection: ") #get user input
    menu_selection = menu_list[int(number)-1] #adjust that lists start at 0
    function = menu_selection[1] #get the function to call

    if menu_selection == menu_1:
        textinput = input("Enter text: ")
        global_list = function(Key,textinput,alphabet)
    elif menu_selection == menu_2:
        textlist = function(Key,global_list,alphabet)
        decrypt_text = delimiter.join(textlist)
        print(decrypt_text)
    elif menu_selection == menu_3:
        function(global_list)
    elif menu_selection == menu_4:
        function()

#------------------


# Part 1 Test
#vigenere_sq()

# Part 2 Test
#encrypt_textlist = encrypt_vigenere(Key,Plaintext,alphabet)
#encrypt_text = delimiter.join(encrypt_textlist)
#print(encrypt_text)

# Part 3 Test
#decrypt_textlist = decrypt_vigenere(Key,encrypt_text,alphabet)
#decrypt_text = delimiter.join(decrypt_textlist)
#print(decrypt_text)