# ls_int = list(map(int, input("Enter Numbers seperated by space : ").split()))
ls = map(lambda x : x.lower(), input("Enter Numbers seperated by space : ").split())
def ls_count(ls):
    counts = dict()
    for i in ls:
        counts[i] = counts.get(i, 0)+1
    return counts
print(ls_count(ls))
