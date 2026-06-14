import string
import os
import time
os.system('cls' if os.name == 'nt' else 'clear')

alph = ' ' + string.ascii_letters + string.digits + string.punctuation
alph = list(alph)
key = ['8', 'f', '=', '^', 'F', 'b', 'W', 'a', '#', '&', 'u', 'C', '6', '}', 't', 'T', '5', 'N', 
       '7', '(', ')', '"', 'i', '[', '~', 'M', 's', '@', 'o', 'l', 'e', 'Y', 'I', 'k', '1', 'K', 
       '9', ':', 'X', '3', 'j', 'x', 'E', 'Q', 'v', "'",  ' ', '`', '*', '>', 'w', 'z', '4', '%', 
       'V', 'B', '2', 'D', 'c', ',', 'p', 'U', 'm', '?', 'd', '!', 'h', 'A', '{', 'J',  'L', ']', 
       '<', '.', ';', '$', 'O', '|', 'g', 'H', '-', 'y', '_', 'q', 'n', 'S', 'G', '\\', 'Z', '/', 
       'R', 'r', 'P', '0', '+']

encrypt_dict = dict(zip(alph, key))
decrypt_dict = dict(zip(key, alph))

is_running = True

while is_running:

        print('encryption program')
        print('1. encrypt')
        print('2. decrypt')
        print('3. end')
        options = input('enter a number: ')
        os.system('cls' if os.name == 'nt' else 'clear')

        match options:
                case '1':
                        # encryption #
                        plain_text = input('encrypt: ')
                        rounds = int(input('how many rounds?: '))
                        encrypted_text = plain_text

                        for round in range(rounds):
                                temp_text = ''
                                for letter in encrypted_text:
                                    temp_text += encrypt_dict.get(letter, letter)
                                encrypted_text = temp_text

                        print('encryption:', encrypted_text)
                        print('')

                case '2':
                        # decryption #
                        encrypted_text = input('decrypt: ')
                        rounds = int(input('how many rounds?: '))
                        plain_text = encrypted_text

                        for round in range(rounds):
                                temp_text = ''
                                for letter in plain_text:
                                    temp_text += decrypt_dict.get(letter, letter)
                                plain_text = temp_text

                        print('decryption:', plain_text)
                        print('')

                case '3':
                        break
                
                case _:
                        
                        print('please enter a valid option')
                        time.sleep(2)
                        continue