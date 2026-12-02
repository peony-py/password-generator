# import random and global variables
import random
import string
from abc import ABC , abstractmethod

# write a class as a main password generator
class password_generator(ABC):
    @abstractmethod
    def password(self,lentgh=8):
        pass

# generate numeric password
class numeric_pass_generator(password_generator):
    letter=string.digits
    def password(self, lentgh=8):
        return "".join(str(random.choice(self.letter))for _ in range(lentgh))

#generate string password
class string_pass_generator(password_generator):
    letter=string.ascii_letters
    def password(self, lentgh=8):
        return "".join(str(random.choice(self.letter)) for _ in range(lentgh))

#generate mix password
class mixed_password_generator(password_generator):
    letter = string.ascii_letters + string.digits
    def password(self, lentgh=8):
        return "".join(str(random.choice(self.letter)) for _ in range(lentgh))

numeric_password = numeric_pass_generator()
print(numeric_password.password())

string_password = string_pass_generator()
print(string_password.password())

mix_password = mixed_password_generator()
print(mix_password.password())
