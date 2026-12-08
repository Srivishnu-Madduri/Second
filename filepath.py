def search_word(file_path):
    search_word=input("Enter a word to search:")
    with open(file_path,'r') as file:
        content=file.readlines()
        for word in content:
            if word.find(search_word)!=-1:
                print("The word is found at index:",content.index(word))
            else:
                print("The word is not found.")
file=open('m','w')
Lines=["this is god \n","the almighty\t"," the ruler"]
file.writelines(Lines)
file.close()
search_word('m')
