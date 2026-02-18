# Actors in Marvel Cinematic Universe (Main Avengers)


actors_mcu = {
    "Robert Downey Jr.",
    "Chris Evans",
    "Chris Hemsworth",
    "Mark Ruffalo",
    "Scarlett Johansson",
    "Jeremy Renner",
    "Tom Hiddleston",
    "Benedict Cumberbatch",
    "Paul Rudd",
    "Brie Larson",
    "Chadwick Boseman"
}

# Actors in DC Extended Universe
actors_dceu = {
    "Henry Cavill",
    "Ben Affleck",
    "Gal Gadot",
    "Jason Momoa",
    "Ezra Miller",
    "Ray Fisher",
    "Margot Robbie",
    "Will Smith",
    "Jared Leto",
    "Zachary Levi"
}

# Actors who have done superhero movies in general (including non-MCU/DCEU)
actors_superhero = {
    "Robert Downey Jr.",
    "Chris Evans",
    "Christian Bale",  # Batman (Dark Knight Trilogy)
    "Tobey Maguire",  # Spider-Man
    "Andrew Garfield",  # Spider-Man
    "Hugh Jackman",  # X-Men
    "Patrick Stewart",  # X-Men
    "Ian McKellen",  # X-Men
    "Ryan Reynolds",  # Deadpool
    "Michael Keaton",  # Batman
    "Ben Affleck",
    "Gal Gadot"
}

_all_universe = actors_superhero | actors_mcu | actors_dceu
_both_mcu_dceu = actors_dceu & actors_mcu
_not_dceu = actors_superhero - actors_mcu
_subset_actors_dceu = (actors_dceu < actors_superhero)
_only_actors_mcu = actors_mcu - actors_dceu - actors_superhero
_superset_all_superhero_actors = actors_superhero >= actors_dceu

print("\n🦸 Actors in Marvel Cinematic Universe:", len(actors_mcu))

print("\n🦇 Actors in DC Extended Universe:", len(actors_dceu) )

print("\n🎭 Actors in superhero movies (any franchise):", len(_all_universe))

print("\n❓ Are there any actors in BOTH MCU and DCEU?", len(_both_mcu_dceu))

print("\n❓ Actors in superhero movies but NOT in MCU?", len(_not_dceu))

print("\n❓ Is the DCEU set a subset of any superhero actors?", (_subset_actors_dceu))

print("\n❓ Actors ONLY in MCU (not in other franchises)?", len(_only_actors_mcu))

print("\n❓ Is all_superhero_actors a superset of DCEU?", _superset_all_superhero_actors)