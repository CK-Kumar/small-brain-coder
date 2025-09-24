# Temperature Converter

A simple web-based temperature conversion tool that allows users to convert between Celsius and Fahrenheit.

## Tech Stack
- **HTML5** – Semantic markup and structure.
- **CSS3** – Flexbox layout, responsive design with media queries.
- **Vanilla JavaScript (ES6)** – Handles conversion logic and DOM interaction.

## Features
- Convert Celsius to Fahrenheit.
- Convert Fahrenheit to Celsius.
- Real‑time result display.
- Clear button to reset the form.
- Responsive layout for desktop and mobile devices.

## Setup Instructions
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate into the project folder:
   ```bash
   cd temperature-converter
   ```
3. Open `index.html` in any modern web browser (no build steps or package managers required).

## Usage Guide
1. **Enter a value** in the *Temperature* input field.
2. **Select the conversion direction**:
   - *Celsius → Fahrenheit* (default)
   - *Fahrenheit → Celsius*
3. Click the **Convert** button.
4. The result appears below the form, describing the converted temperature.
5. To start over, click the **Clear** button which resets the form and removes the result.

## Development Notes
- **`index.html`** – Contains the markup for the form, result region, and overall page structure.
- **`style.css`** – Provides styling using Flexbox for layout, media queries for responsiveness, and visual polish.
- **`script.js`** – Listens for button clicks, reads user input, performs the conversion, and updates the DOM. It is linked in `index.html` with the `defer` attribute to ensure the script runs after the HTML is parsed.
- **Extending the project** – To add additional temperature scales (e.g., Kelvin), you would:
  1. Update the form in `index.html` with new radio options.
  2. Extend the conversion logic in `script.js` to handle the new cases.
  3. Adjust any UI text in `style.css` if needed.

## License
MIT (placeholder)

![Demo](demo.png)
