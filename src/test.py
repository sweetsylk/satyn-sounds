import music21, pretty_midi, numpy
"""
This is just a quick test to check if libraries work :)

"""
print("music21", music21.__version__)
print("pretty_midi", pretty_midi.__version__)
print("numpy", numpy.__version__)

chorale = music21.corpus.parse("bach/bwv66.6")
soprano = chorale.parts[0] # each index within the chorale represents a signular voice (in this case its the sopranos :) )
print("Key:", chorale.analyze("key")) #analyses key via krumhansi schmuckler algorithm.

first_notes = []

for n in soprano.recurse().notes:
    first_notes.append(n.nameWithOctave)

print("First notes:", first_notes[:8])