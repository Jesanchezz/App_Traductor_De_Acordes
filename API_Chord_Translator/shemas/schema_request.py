from marshmallow import Schema, validates, fields, ValidationError

class ChordSchema(Schema):  
    chords_to_translate = fields.List(fields.String(), required=True)
    tuning = fields.String(required=True)

    @validates('tuning')
    def validate_tuning(self, value):
        VALID_TUNINGS = [
            'E_standard', 'D_sharp', 'Drop_D', 'D_standard',
            'Drop_C', 'C_sharp', 'Drop_B', 'Drop_A',
            'Drop_C_sharp', 'C_standard'
        ]

        if value not in VALID_TUNINGS:
            raise ValidationError(f"Invalid tuning: {value}. It must be one like C_sharp D_standar.")
        

    @validates('chords_to_translate')
    def validate_chords(self, value):
        value_upper = [chord.upper() for chord in value]
        VALID_CHORDS = [
            'A', 'A#', 'B', 'C', 'C#', 'D', 'D#',
            'E', 'F', 'F#', 'G', 'G#'
        ]
        
        for chord in value_upper:
            if chord not in VALID_CHORDS:
                raise ValidationError(f"Invalid chord: {chord}. It must be one like: C-C#-D")
      