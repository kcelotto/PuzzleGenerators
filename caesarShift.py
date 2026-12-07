import random
def caesarShift(message):
  shifted = random.randrange(1,25);
  alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l',
              'm','n','o','p','q','r','s','t','u','v','w','x','y','z'];
  newMessage = ''
  for char in message:
    if char.lower() in alphabet:
      initialIndex = alphabet.index(char.lower());
      newMessage += alphabet[(initialIndex + shifted) % 26];
    else:
      newMessage += (char);
  print(newMessage);

