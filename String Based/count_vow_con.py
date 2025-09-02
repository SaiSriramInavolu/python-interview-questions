sentence = input("Enter String or a Sentence : ")
def count_vow_cons(sentence):
    cleaned = "".join([ch.lower() for ch in sentence if ch.isalpha()])
    vow = {'a','e','i','o','u'}
    res_vow=0
    res_cons=0
    for ch in cleaned:
        if ch in vow:
            res_vow+=1
        else:
            res_cons+=1
    return {'vowels_count' : res_vow, 'consonents_count' : res_cons}

print(count_vow_cons(sentence))
