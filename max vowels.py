#code to find string with maximum vowels in the string where upper and lower case is also considerd as vowels
'''words=(input().split())
max_count=0
max_word=''
v='aeiouAEIOU'
for word in words:
    count=0
    for ch in word:
        if ch in v:
            count+=1
    if count>max_count:
        max_count=count
        max_word=word
print(max_word)'''



'''
def vowels_count(word):
    return sum(1 for ch in word if ch in vowel)
word=input().split()
vowel="AEIOUaeiou"
r=max(word,key=vowels_count)
print(r)'''