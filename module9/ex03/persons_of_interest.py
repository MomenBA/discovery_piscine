#!/usr/bin/env python

def famous_births(people):
    sorted_people = sorted(
        people.items(),
        key=lambda person: person[1]["date_of_birth"]
    )

    for _, details in sorted_people:
        print(
            f'{details["name"]} is a great scientist '
            f'born in {details["date_of_birth"]}.'
        )


women_scientists = {
    "ada": {"name": "Ada Lovelace", "date_of_birth": "1815"},
    "cecilia": {"name": "Cecila Payne", "date_of_birth": "1900"},
    "lise": {"name": "Lise Meitner", "date_of_birth": "1878"},
    "grace": {"name": "Grace Hopper", "date_of_birth": "1906"}
}

famous_births(women_scientists)
