class India:

    def capital(self):
        print("New Delhi is the capital city of India.")

    def language(self):
        print("Hindi is the spoken laguage of India.")

    def type(self):
        print("India is a developing country.")

class England:

    def capital(self):
        print("\nLondon is the capital city of England.")

    def language(self):
        print("English is the spoken laguage of England.")

    def type(self):
        print("England is a developed country.")


obj_ind = India()
obj_eng = England()

for country in (obj_ind, obj_eng):
    country.capital()
    country.language()
    country.type()