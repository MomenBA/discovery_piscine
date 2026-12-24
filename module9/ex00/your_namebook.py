#!/usr/bin/env python

def array_of_names(persons):
    """Return full names with each first letter capitalized."""
    return [f"{first.capitalize()} {last.capitalize()}" for first, last in persons.items()]


persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier",
}

print(array_of_names(persons))
