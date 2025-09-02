s1,s2 = input("Enter the strings seperated by space : ").split()
def is_anagram(s1,s2):
    if len(s1)!=len(s2):
        return False
    counts={}
    for ch in s1:
        counts[ch]=counts.get(ch,0)+1
    for ch1 in s2:
        if ch1 not in counts:
            return False
        counts[ch1]-=1
    for count in counts.values():
        if count != 0:
            return False
    return True


print(is_anagram(s1,s2))  



