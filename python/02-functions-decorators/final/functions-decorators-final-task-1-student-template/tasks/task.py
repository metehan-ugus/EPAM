from typing import List

def split(data: str, sep=None, maxsplit=-1):
    if data == "":
        return []
    
    if sep is None:
        n = len(data)
        i = 0
        while i < n and data[i].isspace():
            i += 1
        if i >= n:
            return []

        tokens = []
        splits_done = 0

        while i < n and (maxsplit < 0 or splits_done < maxsplit):
            start = i
            while i < n and not data[i].isspace():
                i += 1
            tokens.append(data[start:i])
            splits_done += 1
            while i < n and data[i].isspace():
                i += 1

        if i < n:
            tokens.append(data[i:])
        return tokens

    sep_len = len(sep)
    tokens = []
    i = 0
    splits_done = 0
    n = len(data)
    start = 0

    while i < n:
        if data.startswith(sep, i) and (maxsplit < 0 or splits_done < maxsplit):
            tokens.append(data[start:i])
            i += sep_len
            start = i
            splits_done += 1
        else:
            i += 1

    tokens.append(data[start:])
    return tokens

if __name__ == '__main__':
    assert split('') == []
    assert split(',123,', sep=',') == ['', '123', '']
    assert split('test') == ['test']
    assert split('Python    2     3', maxsplit=1) == ['Python', '2     3']
    assert split('    test     6    7', maxsplit=1) == ['test', '6    7']
    assert split('    Hi     8    9', maxsplit=0) == ['Hi     8    9']
    assert split('    set   3     4') == ['set', '3', '4']
    assert split('set;:23', sep=';:', maxsplit=0) == ['set;:23']
    assert split('set;:;:23', sep=';:', maxsplit=2) == ['set', '', '23']