"""Solution crypto-05 : décodage hexadécimal puis chiffre Atbash (A<->Z, B<->Y, ...)."""


def atbash(s: str) -> str:
    out = []
    for c in s:
        if c.isupper():
            out.append(chr(ord('Z') - (ord(c) - ord('A'))))
        elif c.islower():
            out.append(chr(ord('z') - (ord(c) - ord('a'))))
        else:
            out.append(c)
    return "".join(out)


data = open("message.txt").read().strip()
step1 = bytes.fromhex(data).decode()
print("Après hex    :", step1)

flag = atbash(step1)
print("Après Atbash :", flag)
