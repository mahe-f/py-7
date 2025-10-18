text=input("Enter a sentence : ")
text=text.split()
b=0
for wrd in text:
    wrdlen=len(wrd)
    if wrdlen>b:
        b=wrdlen

print("\n largest word: ")
for wrd in text:
    wrdlen=len(wrd)
    if wrdlen==b:
        print(wrd)