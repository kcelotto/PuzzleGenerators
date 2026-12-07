import random;
ALPHABET = ['a','b','c','d','e','f','g','h','i','j','k','l',
              'm','n','o','p','q','r','s','t','u','v','w','x','y','z'];

def caesarShift(message):
  """This function shifts the alphabet 
    by a random amount to convert the message."""
  shifted = random.randrange(1,25);
  newMessage = ''
  for char in message:
    if char.lower() in ALPHABET:
      initialIndex = ALPHABET.index(char.lower());
      newMessage += ALPHABET[(initialIndex + shifted) % 26];
    else:
      newMessage += (char);
  print(newMessage);


def cryptogramGenerator(message):
  """This scrambles the alphabet and generates the 
    the message with the new alphabet to create a simple cryptogram"""
  shuffledAlphabet = ALPHABET.copy();
  random.shuffle(shuffledAlphabet);
  cryptoMessage = ''
  while shuffledAlphabet == ALPHABET:
      random.shuffle(shuffledAlphabet);
  for char in message:
    if char.lower() not in ALPHABET:
      cryptoMessage = cryptoMessage + char;
    else:
      alphabetIndex = ALPHABET.index(char.lower());
      cryptoMessage = cryptoMessage + shuffledAlphabet[alphabetIndex];
  print(cryptoMessage);
