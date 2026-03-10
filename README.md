# MittMuse: Transform Images into Beautiful CSS Stylesheets 🎨

Welcome to **MittMuse**, your creative companion for crafting stunning CSS stylesheets from any image! Developed by Mittwald, this tool is designed to empower developers by seamlessly transforming image color palettes into styled, ready-to-use CSS. MittMuse makes it effortless to generate, save, and even demo your designs immediately in the browser.

## Features
- **Convert Images to CSS**: Automagically generate a CSS stylesheet from an image URL.
- **Palette Detection**: Extract the color palette from images and translate them into reusable CSS variables.
- **Instant Demos**: Create an HTML demo page alongside your CSS to showcase the result in action.
- **Built-in HTTP Server**: Quickly view your demo in your browser with a single command.
- **Simple and Friendly**: Designed for developers of all experience levels, MittMuse is user-friendly, with an encouraging console experience.

---

## Installation

### 1. Clone and Navigate to the Repository
Clone this repository to your local machine:
```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### 2. Install Dependencies
Install the required Python package using `pip`. Ensure you are running Python 3.7 or later:
```bash
pip install openai==0.27.8
```

---

## Getting Started with MittMuse

MittMuse has two main modes to help you get started:

### **1. Generate a CSS Stylesheet**
Use MittMuse to create a CSS stylesheet from any public image URL with a single command:
```bash
python main.py <image_url> --api-key <your_api_key>
```

#### Example:
Generate a stylesheet from an image:
```bash
python main.py "https://example.com/path/to/image.png" --output style.css --api-key YOUR_API_KEY
```

- The tool automatically extracts the color palette from the image.
- It creates a **semantic CSS stylesheet**, assigning the palette colors to CSS variables and applying them to elements like `body`, `h1`, `h2`, and `.button`.

### **2. Use the Demo Wizard**
Enhance your experience by previewing your CSS in action with the **demo wizard**. The wizard generates an example `index.html` page featuring your stylesheet. It allows you to test and polish your design live in the browser!

#### Running the Demo Wizard:
Add the `--demo` flag to launch the demo wizard:
```bash
python main.py "https://example.com/path/to/image.png" --demo --api-key YOUR_API_KEY
```

#### What happens:
- After generating the CSS, the wizard will ask for a location and file name to save your CSS and demo files.
- A live preview is set up by spinning up a local server at **http://localhost:8000** and automatically opening the demo in your default browser.

---

## Example Output

### Console Output Example:
```
✨ Connecting to the model to create your custom CSS stylesheet...
🌟 Success! Your CSS stylesheet has been created!
--------------------
:root {
  --primary-color: #abcdef;
  --secondary-color: #123456;
  --accent-color: #fedcba;
}

body {
  background-color: var(--primary-color);
  font-family: Arial, sans-serif;
}

h1 {
  color: var(--secondary-color);
}
...
--------------------
✅ CSS stylesheet successfully saved to 'style.css'.
💎 ----- Welcome to the Demo Wizard! Let’s create a demo together! ----- 💎
📂 Enter a name for the CSS file (e.g., style.css):
...
🌟 Opening the demo in your default browser: http://localhost:8000/index.html

Demo page up and running. Have fun! Press ENTER to quit ✨
💖 Goodbye! Thanks for using the demo wizard. See you next time!
```

### Demo Page Example:
The demo page will display:
- **The original image** (as referenced by the `image_url`) for visual comparison.
- Styled web elements including:
  - Headers (`h1`, `h2`)
  - Paragraphs (`p`) and links (`a`)
  - Buttons with a default `.button` class.

View the demo live at: **http://localhost:8000/index.html**

---

## Tool Options and Arguments

| Argument       | Description                                                                 |
|----------------|-----------------------------------------------------------------------------|
| `image_url`    | The URL to the input image file.                                            |
| `-o, --output` | Save the generated CSS stylesheet to the specified file path.               |
| `--api-key`    | OpenAI (or compatible) API key for accessing the model.                     |
| `--api-host`   | The API endpoint URL for OpenAI or compatible self-hosted models. (Optional)|
| `--model`      | Specify the model to use (default: Devstral-Small-2-24B-Instruct-2512).     |
| `--demo`       | Run the demo wizard to preview styles in action with generated HTML.        |

---

## Tips for Best Results
- Ensure your image URLs are **publicly accessible** and direct to image files (e.g., `.jpg`, `.png`).
- For the best experience, use high-quality representative images with clear color palettes.
- Running the demo? Choose a clear CSS file name like `style.css` and let the wizard handle the rest.

---

## About MittMuse
This tool was born out of our passion to empower developers to do their best work creatively and efficiently.

Of course, MittMuse itself was written using AI, in order to speed up the poc creation and for documentation.

If you love MittMuse, share your feedback or ideas with us! 💻