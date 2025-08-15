document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('chord-form');
    const addChordButton = document.getElementById('add-chord');
    const loadingMessage = document.getElementById('loading-message');

    let countAddedChords = 0;

    addChordButton.addEventListener('click', () => {
        countAddedChords++;     
        const newChordContainer = document.getElementById('chord-container');
        newChordContainer.innerHTML += `
        <label>Acorde ${3+countAddedChords}:</label>
        <input list="chords" class="chord-input" placeholder="Ej: C" required>
        `;
    });

    const showMessage = (content) =>{
        loadingMessage.style.display = 'block';
        loadingMessage.innerHTML = `
            <div class="bounce-content">
                <p>${content}</p>
            </div> `;
    }
    
    const showResults = (translatedChords) => {
        setTimeout(() => {
            const resultDiv = document.getElementById('result');
            resultDiv.innerHTML = ''; 

            let htmlResult = `<h2>Resultados:</h2>`;
            translatedChords.translated_chords.forEach((chord, index) => {
                htmlResult += `<p><b>Chord ${index + 1}</b>: ${chord}</p>`;
            });

            resultDiv.innerHTML = htmlResult;
        }, 2700);
    }

    const hideMessage = (delay = 2500) =>{
        setTimeout(() => {
            // loadingMessage.remove();
            loadingMessage.style.display = 'none';                
        }, delay);
    }

    form.addEventListener('submit', async (event) => {
        event.preventDefault();
        const tunningInput = document.getElementById('tuning-select').value;
        const chordInput = Array.from(document.getElementsByClassName('chord-input'));
        const chordList = chordInput.map((input) => input.value);
        console.log(`Tuning: ${tunningInput}`);
        console.log(`Chords: ${chordList}`);
        
  
        const request = 
        {chords_to_translate: chordList,
        tuning: tunningInput};
  
       const response = await fetch('http://localhost:5000/translate-chord',{
            method: 'POST',
            headers:{
                'Content-Type': 'application/json'
            },
            body:JSON.stringify(request)
        })


        showMessage('Traduciendo acordes...');
        hideMessage();

        if(response.ok) {
            const translatedChords = await response.json();
            form.reset();
            console.log('Translated Chords:', translatedChords.translated_chords);
            showResults(translatedChords);
        }
        
        else{
            console.error('Error al traducir los acordes:', response.statusText);

            if(response.status === 400) {
                showMessage('Solicitud incorrecta. Por favor, verifica los acordes ingresados.');
                hideMessage();
                form.reset();
            }
        }
    });
});