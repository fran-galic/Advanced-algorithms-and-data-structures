from typing import Tuple


def rabin_karp(pattern: str, txt: str, q: int = 101, d: int = 256) -> list:
    M, N, i, j, p, t, h = len(pattern), len(txt), 0, 0, 0, 0, 1
    res = []
    for i in range(M - 1):
        h = (h * d) % q
    for i in range(M):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(txt[i])) % q
    for i in range(N - M + 1):
        if p == t:
            for j in range(M):
                if txt[i + j] != pattern[j]:
                    break
                else:
                    j += 1
            if j == M:
                res.append(i)
        if i < N - M:
            t = (d * (t - ord(txt[i]) * h) + ord(txt[i + M])) % q
            if t < 0:
                t = t + q
    return res


def search_string(D: list, L: list, dict_len: int = 4) -> Tuple[int, int]:
    for j in range(len(L), 0, -1):
        r1 = rabin_karp(L[0:j], D + L)
        r2 = list(filter(lambda x: x < dict_len, r1))
        if len(r2) > 0:
            i = (dict_len - 1) - max(r2)
            return (i, j)
    return (-1, -1)

def LZ77_encode(input: str, dict_len: int = 4, la_len: int = 4) -> list:
    debug = False

    if not input:
        return []
    if la_len <= 0 or dict_len <= 0:
        return [(0, 0, ch) for ch in input]

    # lookahed spremnik, dictiorniy sprmenik i ostatak
    L, I = input[:la_len], input[la_len:]
    D = (L[0] * dict_len) if L else (" " * dict_len)

    res = []
    res.append(L[0])

    if debug:
        print(f"[init] D='{D}' L='{L}' I='{I}'")

    while len(L) > 0:
        i, j = search_string(D, L, dict_len)

        if i == -1:
            i, j, k = 0, 0, L[0]
        else:
            if j == len(L):
                j, k = j - 1, L[-1]
            else:
                k = L[j]

        res.append((i, j, k))

        if debug:
            print(f"[step] D='{D}' L='{L}' -> ({i},{j},'{k}')")

        T = D + L + I
        shift = j + 1
        D = T[shift:shift + dict_len]
        L = T[shift + dict_len:shift + dict_len + la_len]
        I = T[shift + dict_len + la_len:]

    return res

