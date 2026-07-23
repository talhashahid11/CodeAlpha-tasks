import random


def generate_music(
        notes,
        length=50
):

    generated = []

    for _ in range(length):

        generated.append(
            random.choice(
                notes
            )
        )

    return generated