from music21 import (
    stream,
    note
)


def save_midi(
        notes,
        filename
):

    midi_stream = (
        stream.Stream()
    )

    for item in notes:

        n = note.Note(
            item
        )

        midi_stream.append(
            n
        )

    midi_stream.write(
        "midi",
        fp=filename
    )