#Dmytro Stefko WCY23KY3S1
#Protokol SKID3 w srodowisku SageMath

#kody zaimplementowanych funkcji:

import hashlib
import hmac
import binascii

#funkcja do tworzenia HMAC
def g_hmac(key, *args):
    try:
        key_bytes = binascii.unhexlify(key) #format HEX konwertuje na bajty
    except (binascii.Error, ValueError):
        key_bytes = key.encode() #format str konwertuje na bajty
    msg = ''.join([str(a) for a in args]) #laczymy wszystkie argumenty w jeden ciag 
    return hmac.new(key_bytes, msg.encode(), hashlib.sha3_512).hexdigest()

#funkcja do tworzenia liczby z imienia/nazwiska 
def name_to_rand(name):
    d = hashlib.sha3_512() #tworzy funkcje skrotu SHA3-512
    d.update(name.encode())
    return int(d.hexdigest(), 16) % (2^32)

#sekwencje wywolan funkcji realizujacych kroki protokolu:

#klucz wspolny (tekstowy lub hex)
K = "Wiedza_Ambicja_Technologia_dmytro_stefko"

#krok 1 - A wybiera RandA i wysyla je do B
#RandA - generowane z imienia A
RandA = name_to_rand("Dmytro")
print("Krok 1")
print("A generuje RandA =", RandA)
print("A -> B (wysyla)")
#Po uruchomieniu programu: RandA= 2282364692 , wyslane do B

#krok 2 - B wybiera RandB oraz generuje HMAC(RandA, RandB, B)
#RandB - generowane z nazwiska B
RandB = name_to_rand("Stefko")
hmac_b = g_hmac(K, RandA, RandB, "B")
print("\nKrok 2")
print("B generuje RandB =", RandB)
print("B generyje HMAC_B = HMAC_K(RandA, RandB, 'B') =", hmac_b)
print("B -> A(wysyla)")
#Po uruchomieniu programu: RandB = 3216684049 , HMAC_B = 56e44b8e871f3a41dfeaf57144de78167f393da302e515b221cdef808dc81173a4e969628fa4176c376b27a2d86da2832736b36a7409a0fa6b326ad6333369e3, wysyla do A

#krok 3 - A weryfikuje HMAC od B i jesli poprawny, wysyla HMAC(RandB, A)
test_hmac_b = g_hmac(K, RandA, RandB, "B")
print("\nKrok 3")
if hmac_b == test_hmac_b:
    print("[NICE, NICE] (HMAC_B poprawny - A kontynuuje)")
    hmac_a = g_hmac(K, RandB, "A")
    print("A oblicza HMAC_A = HMAC_K(RandB, 'A') =", hmac_a)
    print("A -> B(wysyla)")
else:
    print("[FAIL] (HMAC_B niepoprawny - A przerywa protocol)")
#Po uruchomieniu programu: HMAC_A= e3d70a013558db0527be657679565390a9383d5f73b3eb05062b318272de1f785ab6a0b35a693ed33f2792ea616f7af1ad37dfad7700893fa1e0b24c40de0dcc, jesli weryfikacja jest poprawna to wysyla do B

# Krok 4 - uzytkownik B weryfikuje HMAC od A
test_hmac_a = g_hmac(K, RandB, "A")
print("\nKrok 4")
if hmac_a == test_hmac_a:
    print("[NICE, NICE] (HMAC_A poprawny - B ma pewnosc, ze komunikuje sie z A)")
else:
    print("[FAIL] (HMAC_A niepoprawny - B przerywa protokol)")
#Po uruchomieniu programu: [NICE, NICE] (HMAC_A poprawny - B ma pewnosc, ze komunikuje sie z A)
#___________________________________________________________________
#Output:
#Krok 1
#A generuje RandA = 2282364692
#A -> B (wysyla)

#Krok 2
#B generuje RandB = 3216684049
#B generyje HMAC_B = HMAC_K(RandA, RandB, 'B') = 56e44b8e871f3a41dfeaf57144de78167f393da302e515b221cdef808dc81173a4e969628fa4176c376b27a2d86da2832736b36a7409a0fa6b326ad6333369e3
#B -> A(wysyla)

#Krok 3
#[NICE, NICE] (HMAC_B poprawny - A kontynuuje)
#A oblicza HMAC_A = HMAC_K(RandB, 'A') = e3d70a013558db0527be657679565390a9383d5f73b3eb05062b318272de1f785ab6a0b35a693ed33f2792ea616f7af1ad37dfad7700893fa1e0b24c40de0dcc
#A -> B(wysyla)

#Krok 4
#[NICE, NICE] (HMAC_A poprawny - B ma pewnosc, ze komunikuje sie z A)



