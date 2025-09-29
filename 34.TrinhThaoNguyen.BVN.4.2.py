def caesar_encrypt(plaintext: str, k: int) -> str:
    shift = k % 26
    result = []
    for ch in plaintext:
        if 'A' <= ch <= 'Z':
            result.append(chr((ord(ch) - ord('A') + shift) % 26 + ord('A')))
        elif 'a' <= ch <= 'z':
            result.append(chr((ord(ch) - ord('a') + shift) % 26 + ord('a')))
        else:
            result.append(ch)
    return ''.join(result)


if __name__ == "__main__":
    P = "TrinhThaoNguyen"
    k = 34  # khóa dịch
    C = caesar_encrypt(P, k)
    print("Plaintext:", P)
    print("Shift k:", k, "(effective shift:", k % 26, ")")
    print("Ciphertext:", C)
