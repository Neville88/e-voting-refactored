import os
import random
import string
import hashlib


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\n  Press Enter to continue...")


def generate_voter_card_number():
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=12))


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()