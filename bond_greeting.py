def bond_greeting(first, last):
    """
    Does the bond greeting
    :param first: first name
    :param last: last name
    :return: the greeting
    """
    return f"The name is:{last}, {first} {last}"

print(bond_greeting("James", "Bond"))


def bond_greeting(first, last, lang):
    """
    Does the bond greeting
    :param first: first name
    :param last: last name
    :param lang: language
    :return: the greeting
    """
    if lang == "en":
        return english_greeting(first, last)
    elif lang == "fr":
        return french_greeting(first, last)
    elif lang == "esp":
        return spanish_greeting(first, last)

def english_greeting(first, last):
    return f"The name is:{last}, {first} {last}"

def french_greeting(first, last):
    return f"Je mapelle:Le{last}, {first} Le{last}"

def spanish_greeting(first, last):
    return f"Me llamo:{last}ito, {first}ito {last}ito"

print(bond_greeting("James", "Bond", lang = "en"))
print(bond_greeting("James", "Bond", "fr"))

