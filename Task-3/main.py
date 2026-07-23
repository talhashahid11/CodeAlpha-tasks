from src.notes import notes

from src.generator import (
    generate_music
)

from src.midi_writer import (
    save_midi
)

print("="*50)
print("CODEALPHA TASK 3")
print("AI MUSIC GENERATOR")
print("="*50)

generated_notes = (
    generate_music(
        notes,
        length=50
    )
)

print(
    "\nGenerated Notes:\n"
)

print(
    generated_notes
)

save_midi(
    generated_notes,
    "output/generated_music.mid"
)

print(
    "\nMusic Saved Successfully!"
)

print(
    "\nFile:"
)

print(
    "output/generated_music.mid"
)