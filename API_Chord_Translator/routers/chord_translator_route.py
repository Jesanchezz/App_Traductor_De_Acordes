from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from Chord_Translator.chord_translator import (
    get_semitone_offset, translate_chord
)
from shemas.schema_request import ChordSchema

chord_translator_bp = Blueprint('chord_translator', __name__)

@chord_translator_bp.route('/translate-chord', methods=['POST'])
def manage_chord_translater_route():
    data = request.get_json()
    validate_shema = ChordSchema()

    try:
        validate_data = validate_shema.load(data)
    
    except ValidationError as err:
        return jsonify(err.messages), 400

    semitone = get_semitone_offset(validate_data['tuning'])
    response = translate_chord(validate_data['chords_to_translate'], semitone)
   
    return jsonify(response), 200