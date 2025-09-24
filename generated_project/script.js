// Temperature Converter Script
// Constants & DOM References
const tempInput = document.getElementById('temp-input');
const directionInputs = document.getElementsByName('direction');
const convertBtn = document.getElementById('convert-btn');
const clearBtn = document.getElementById('clear-btn');
const resultSection = document.getElementById('result');

// Utility Functions
/**
 * Returns the selected conversion direction ('c2f' or 'f2c').
 */
function getSelectedDirection() {
  const selected = document.querySelector('input[name="direction"]:checked');
  return selected ? selected.value : null;
}

/**
 * Checks if a value is numeric after trimming whitespace.
 * @param {string} value
 * @returns {boolean}
 */
function isNumeric(value) {
  if (typeof value !== 'string') return false;
  const trimmed = value.trim();
  return trimmed !== '' && !isNaN(trimmed);
}

// Conversion Functions
function celsiusToFahrenheit(c) {
  return (c * 9) / 5 + 32;
}

function fahrenheitToCelsius(f) {
  return ((f - 32) * 5) / 9;
}

// Validation & UI Update
/**
 * Validates the temperature input. Adds or removes the .error class.
 * @returns {number|null} Parsed number if valid, otherwise null.
 */
function validateInput() {
  const value = tempInput.value;
  if (!isNumeric(value)) {
    tempInput.classList.add('error');
    return null;
  }
  tempInput.classList.remove('error');
  return Number(value.trim());
}

/**
 * Displays a message in the result section with a simple fade‑in effect.
 * @param {string} message
 */
function displayResult(message) {
  resultSection.textContent = message;
  // Add a fade‑in class for UX; ensure the class exists in CSS.
  resultSection.classList.remove('fade-in');
  // Trigger reflow to restart animation
  void resultSection.offsetWidth;
  resultSection.classList.add('fade-in');
}

// Event Handlers
convertBtn.addEventListener('click', () => {
  const value = validateInput();
  if (value === null) {
    displayResult('Please enter a valid numeric temperature.');
    return;
  }
  const direction = getSelectedDirection();
  const converted = direction === 'c2f' ? celsiusToFahrenheit(value) : fahrenheitToCelsius(value);
  const rounded = Math.round(converted * 100) / 100; // round to 2 decimal places
  const unitFrom = direction === 'c2f' ? '°C' : '°F';
  const unitTo = direction === 'c2f' ? '°F' : '°C';
  displayResult(`${value}${unitFrom} = ${rounded}${unitTo}`);
});

clearBtn.addEventListener('click', () => {
  tempInput.value = '';
  resultSection.textContent = '';
  tempInput.classList.remove('error');
});

// Export functions for testing (exposed on the global window object)
window.tempConverter = {
  celsiusToFahrenheit,
  fahrenheitToCelsius,
  isNumeric,
  getSelectedDirection,
  validateInput,
};
