document.addEventListener('DOMContentLoaded', () => {
    const userInput = document.getElementById('user-input');
    const suggestionBox = document.getElementById('suggestion-box');
    const suggestionText = document.getElementById('suggestion-text');
    const acceptButton = document.getElementById('accept-button');
    const thinkingIndicator = document.getElementById('thinking-indicator');
    const suggestionContent = document.getElementById('suggestion-content');

    let debounceTimeout;

    // --- Debounce Function ---
    // This function waits for the user to stop typing before calling the API
    function debounce(func, delay) {
        clearTimeout(debounceTimeout);
        debounceTimeout = setTimeout(func, delay);
    }

    async function getCorrection() {
        const text = userInput.value;

        // Don't send requests for very short or empty text
        if (text.trim().length < 5) {
            suggestionBox.classList.add('hidden');
            return;
        }

        // Show loading state
        suggestionBox.classList.remove('hidden');
        thinkingIndicator.style.display = 'flex';
        suggestionContent.style.display = 'none';

        try {
            const response = await fetch('/autocorrect', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ text: text })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok.');
            }

            const data = await response.json();

            // If the correction is different from the original text, show it
            if (data.corrected_text && data.corrected_text !== text) {
                suggestionText.textContent = data.corrected_text;
                thinkingIndicator.style.display = 'none';
                suggestionContent.style.display = 'block';
            } else {
                // Hide the box if there's no correction
                suggestionBox.classList.add('hidden');
            }

        } catch (error) {
            console.error('Error:', error);
            suggestionBox.classList.add('hidden');
        }
    }

    // --- Event Listeners ---
    userInput.addEventListener('input', () => {
        // Wait 700ms after user stops typing before making the API call
        debounce(getCorrection, 700);
    });

    acceptButton.addEventListener('click', () => {
        userInput.value = suggestionText.textContent;
        suggestionBox.classList.add('hidden');
        userInput.focus(); // Put cursor back in the textarea
    });
});