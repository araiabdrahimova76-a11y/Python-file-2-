def analyze_text(text):
    t = ''.join(c.lower() if c.isalpha() or c==' ' else ' ' for c in text)
    vowels=set(); seen=set(); res=[]
    for w in t.split():
        for c in w:
            if c in 'aeiouy': vowels.add(c)
        if len(w)>=5 and w[0]==w[-1] and w not in seen:
            res.append(w); seen add(w)
        return len(vowels), ' '.join(res)