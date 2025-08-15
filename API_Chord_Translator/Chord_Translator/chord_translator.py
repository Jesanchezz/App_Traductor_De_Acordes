from .musical_scale import musical_scale

def get_semitone_offset(tuning:str):
    if tuning == 'E_standard':
        return 0
    elif tuning == 'D_sharp':
        return 1
    elif tuning == 'Drop_D' or tuning == 'D_standard':
        return 2
    elif tuning == 'Drop_C' or tuning == 'C_sharp':
        return 3
    elif tuning == 'Drop_B':
        return 5
    elif tuning == 'Drop_A':
        return 7
    elif tuning == 'Drop_C_sharp' or tuning == 'C_standard':
        return 4
    else:
        raise ValueError("Unknown tuning: {}".format(tuning))

def translate_chord(chords_to_translate:list[str], semitone_offset:int):
    translated_chords = []
    chords_to_translate_upper= [chord.upper() for chord in chords_to_translate]
    for chord in chords_to_translate_upper:
        for i in range(0, len(musical_scale)):
            if chord == musical_scale[i]:
                translated_chords.append(musical_scale[i-semitone_offset])
    
    return {"translated_chords":translated_chords}
