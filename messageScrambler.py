import random;
# scrambles each word individually in a message
def messageScrambler(message):
  words = message.split();
  scrambledMessage = '';
  for word in words:
    letters = list(word);
    random.shuffle(letters)
    print(letters);
    scrambledMessage = scrambledMessage + " " + "".join(letters);
  print (scrambledMessage);
