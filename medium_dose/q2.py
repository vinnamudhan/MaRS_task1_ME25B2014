#MaRS task1 2nd question
#me25b2014

morse = {
    ".-":"A","-...":"B","-.-.":"C","-..":"D",".":"E",
    "..-.":"F","--.":"G","....":"H","..":"I",".---":"J",
    "-.-":"K",".-..":"L","--":"M","-.":"N","---":"O",
    ".--.":"P","--.-":"Q",".-.":"R","...":"S","-":"T",
    "..-":"U","...-":"V",".--":"W","-..-":"X","-.--":"Y","--..":"Z"
}

def decode_morse(code):
    words = code.split("   ") #spaces between words have 3 spaces
    result = []
    for i in words:
        letters = i.split()
        decoded = ""
        for j in letters:
            decoded += morse.get(j, "")
        result.append(decoded)
    return " ".join(result)

code=input("Enter the morse code :")
print(decode_morse(code))
