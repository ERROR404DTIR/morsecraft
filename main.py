#!/usr/bin/env python3
"""MorseCraft: text/Morse conversion and simple WAV tone generation."""
import argparse, math, struct, wave
MORSE = {
"A":".-","B":"-...","C":"-.-.","D":"-..","E":".","F":"..-.","G":"--.","H":"....","I":"..","J":".---","K":"-.-","L":".-..","M":"--","N":"-.","O":"---","P":".--.","Q":"--.-","R":".-.","S":"...","T":"-","U":"..-","V":"...-","W":".--","X":"-..-","Y":"-.--","Z":"--..",
"0":"-----","1":".----","2":"..---","3":"...--","4":"....-","5":".....","6":"-....","7":"--...","8":"---..","9":"----.",
".":".-.-.-",",":"--..--","?":"..--..","'":".----.","!":"-.-.--","/":"-..-.","(":"-.--.",")":"-.--.-",":":"---...",";":"-.-.-.","=":"-...-","+":".-.-.","-":"-....-","_":"..--.-",'"':".-..-.","$":"...-..-","@":".--.-."
}
REVERSE={v:k for k,v in MORSE.items()}
def encode(text):
    words=[]
    for word in text.upper().split():
        if any(c not in MORSE for c in word): raise ValueError("Unsupported character in input")
        words.append(" ".join(MORSE[c] for c in word))
    return " / ".join(words)
def decode(code):
    out=[]
    for word in code.strip().split(" / "):
        letters=[]
        for token in word.split():
            if token not in REVERSE: raise ValueError("Unknown Morse token: "+token)
            letters.append(REVERSE[token])
        out.append("".join(letters))
    return " ".join(out)
def write_wav(code,path,wpm=15,frequency=650,rate=22050):
    if not 5<=wpm<=40 or not 300<=frequency<=1200: raise ValueError("WPM 5-40; frequency 300-1200 Hz")
    unit=1.2/wpm; frames=bytearray()
    def silence(n): frames.extend(b"\0\0"*int(rate*unit*n))
    def tone(n):
        for i in range(int(rate*unit*n)):
            sample=int(9000*math.sin(2*math.pi*frequency*i/rate))
            frames.extend(struct.pack("<h",sample))
    words=code.split(" / ")
    for wi,word in enumerate(words):
        letters=word.split()
        for li,letter in enumerate(letters):
            for si,symbol in enumerate(letter):
                tone(1 if symbol=="." else 3)
                if si<len(letter)-1: silence(1)
            if li<len(letters)-1: silence(3)
        if wi<len(words)-1: silence(7)
    with wave.open(str(path),"wb") as out:
        out.setnchannels(1); out.setsampwidth(2); out.setframerate(rate); out.writeframes(frames)
def self_test():
    assert encode("SOS HELP")=="... --- ... / .... . .-.. .--."
    assert decode(encode("Hello 2026!"))=="HELLO 2026!"
    try: encode("A#")
    except ValueError: pass
    else: raise AssertionError("invalid input accepted")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",nargs="?",choices=["encode","decode","wav"],default="encode")
    p.add_argument("text",nargs="?")
    p.add_argument("--out",default="morse.wav"); p.add_argument("--wpm",type=int,default=15); p.add_argument("--frequency",type=int,default=650); p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test: self_test(); print("MorseCraft self-test: OK"); return
    if not a.text: p.error("text is required")
    if a.mode=="encode": print(encode(a.text))
    elif a.mode=="decode": print(decode(a.text))
    else: write_wav(encode(a.text),a.out,a.wpm,a.frequency); print("Wrote "+a.out)
if __name__=="__main__": main()
