#se24ucse112
import random
import string

#generate random captcha text
def generate_captcha(length=5):
    letters = string.ascii_uppercase + string.digits
    captcha = ''.join(random.choice(letters) for _ in range(length))
    return captcha

#display captcha
def display_captcha(captcha):
    distorted = " ".join(captcha)
    print("CAPTCHA:", distorted)

#CAPTCHA verification 
def captcha_system():
    captcha = generate_captcha()
    display_captcha(captcha)

    user_input = input("Enter CAPTCHA: ")#write with no spaces

    if user_input == captcha:
        print("Access Granted ")
    else:
        print("Access Denied ")

captcha_system()