from cryptography.fernet import Fernet  #guvenli bi kutuphanedeki sifreleme sistemi fernet


def write_key():
    key = Fernet.generate_key() #fernet rastgele guclu bir anahtar uretir
    with open("key.key", "wb") as key_file:
        key_file.write(key)
#write_key()


def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key  #dosyanin icindeki anahtar okunuyor


key = load_key()
fer = Fernet(key)


def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():                          # dosyayi satir satir okur
            data = line.rstrip()                            # sondaki \nleri kaldirir
            user, passw = data.split("|")                  #iki parcaya ayirir | bunu baz alarak
            print("User:", user, "| Password:",
            fer.decrypt(passw.encode()).decode())     #encode stringi byte(cunku decrypt byte ister, decode tekrar stringe

#decrypt sifreli veriyi orjinal sifreye cevirir
#encrypt de yazdigimiz sifreyi dosyada xxxxx gibi sifreliyor

def add():
    name = input('Account Name: ')
    pwd = input("Password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")


while True:
    mode = input("Would you like to add a new password or view existing ones (view, add), press q to quit? ").lower()
    if mode == "q":
        break
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")
        continue

#key.key’de yazılanla passwordlardaki farklı çünkü key tek, passwordlar çok, ve key onların hepsini çözmek için kullanılıyor