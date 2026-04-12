def decode(text):
    text = text.upper()   #converting to uppercase
    result = ""
    for i in range(len(text)):
        ch = text[i]
        shift = i + 1 #since the shift depends on the position of the letter
        val = ord(ch) - ord('A') #converting the letter to number (A=0, Z=25)
        new_val = (val - shift) % 26 #we are shifting the letter to the left by "shift" positions
        '''modulo is used wrap around the alphabet, for example, if the letter is A,
           and the shift is 1(A is in first position in the message), then modulo makes it so that
           the value wraps back to 25(Z)
        '''
        new_char = chr(new_val + ord('A')) #converting into the new letter
        result += new_char #concatenating the new letter into the result string
    return result

message=input("Enter the message : ")
print("The decoded message is : ", decode(message))
