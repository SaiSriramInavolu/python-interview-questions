word = input("Enter a String : ")
def remove_dup_m(word):
    res = "".join(dict.fromkeys(word))
    return res


# Using set(it retrieves elements O(1) time)

def remove_dup(word):
    char_set = set()
    res=""
    for ch in word:
        if ch not in char_set:
            char_set.add(ch)
            res+=ch
    return res

print(remove_dup(word))

print()

print(remove_dup_m(word))