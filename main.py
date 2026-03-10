import argparse
import openai
import os
import re
from http.server import HTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import webbrowser


def extract_css_from_markdown(markdown):
    """
    Extracts the CSS code block from a Markdown string.

    Args:
        markdown (str): The Markdown string returned by the model.

    Returns:
        str: Extracted CSS code, or None if no CSS block is found.
    """
    css_block = re.search(r"```css\n(.*?)\n```", markdown, re.DOTALL)
    if css_block:
        return css_block.group(1).strip()
    else:
        print("🌟 No CSS block detected in the model's response. Please check the output for details!")
        return None


def generate_stylesheet(image_url, api_key, api_host, model):
    """
    Sends an image URL alongside a structured prompt to a vision-capable OpenAI-compatible model 
    to generate a CSS stylesheet based on the image's color palette.

    Args:
        image_url (str): URL to the input image.
        api_key (str): OpenAI (or compatible self-hosted) API key.
        api_host (str): API host URL for OpenAI or self-hosted models.
        model (str): Model name to use for generating the CSS stylesheet.

    Returns:
        str: The generated CSS stylesheet, or None if an error occurred.
    """
    try:
        # Set API key and custom API host
        openai.api_key = api_key
        openai.api_base = api_host

        # Construct the chat completion request payload
        print("✨ Connecting to the model to create your custom CSS stylesheet...")
        response = openai.ChatCompletion.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert web designer knowledgeable in fine arts. Your task is to analyze colors and expression "
                               "from an image and generate semantic and modern CSS stylesheets "
                               "for professional websites. Content must be expressive and create a high "
                               "recognition value to create powerful brands.",
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Analyze the image at the provided URL and create a valid CSS stylesheet "
                                    "using semantic conventions. Ensure to extract the main color palette and use "
                                    "it as CSS variables. Define styles for `body`, `h1`, `h2`, `p`, `.button`, and `a`. "
                                    "Be expressive: Create a high recognition value compared to the original image. "
                                    "Take image composition into account when creating color palette, color palette must reflect the composition, "
                                    "do not pick colors from image randomly. "
                                    "Make sure the CSS code is valid and well-formatted."
                        },
                        {"type": "image_url", "image_url": {"url": image_url}}
                    ]
                }
            ],
            temperature=0.1  # Set low temperature for deterministic and consistent output
        )

        # Extract the CSS stylesheet from the response with Markdown parsing
        markdown_content = response["choices"][0]["message"]["content"]
        stylesheet = extract_css_from_markdown(markdown_content)

        if stylesheet:
            print("🌟 Success! Your CSS stylesheet has been created!")
        else:
            print(f"💔 Oops! No stylesheet found in response: \n {markdown_content}")
        return stylesheet

    except openai.error.OpenAIError as e:
        print(f"💔 Oops! Something went wrong during the API call: {e}")
        return None
    except Exception as e:
        print(f"💔 Oops! An unexpected error occurred: {e}")
        return None


class SilentHTTPRequestHandler(SimpleHTTPRequestHandler):
    """
    Custom HTTP request handler that silences log messages.
    """
    def log_message(self, format, *args):
        pass  # Suppress logs by overriding this method


def run_demo_wizard(stylesheet, image_url):
    """
    Runs the console wizard to create an example index.html page and applies the provided stylesheet.
    Serves the demo directory and opens a browser tab to display the demo page automatically.

    Args:
        stylesheet (str): The CSS stylesheet to use in the example.
        image_url (str): The image URL to include in the demonstration page.

    Returns:
        None
    """
    print("\n💎 ----- Welcome to the Demo Wizard! Let’s create a demo together! ----- 💎")
    
    # Ask for CSS file name
    css_filename = input("📂 Enter a name for the CSS file (e.g., style.css): ").strip()
    if not css_filename:
        print("⚠️ No CSS file name provided. Exiting demo wizard. Please try again!")
        return

    # Ask for output directory
    output_dir = input("🗂️ Enter the output directory where the demo should be saved (e.g., ./demo): ").strip()
    if not output_dir:
        print("⚠️ No output directory provided. Exiting demo wizard. Please try again!")
        return

    # Create output directory if it doesn't exist
    try:
        os.makedirs(output_dir, exist_ok=True)
        print(f"✅ Directory '{output_dir}' is ready!")
    except Exception as e:
        print(f"❌ Error creating output directory: {e}")
        return

    # Write CSS file
    css_filepath = os.path.join(output_dir, css_filename)
    try:
        with open(css_filepath, "w") as css_file:
            css_file.write(stylesheet)
        print(f"✅ CSS file saved at {css_filepath}")
    except Exception as e:
        print(f"❌ Error saving CSS file: {e}")
        return

    # Write demo HTML file
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Demo Page</title>
        <link rel="stylesheet" href="{css_filename}">
    </head>
    <body>
        <h1>Generated CSS Demo</h1>
        <p>This page demonstrates the CSS generated by analyzing the provided image.</p>
        <img src="{image_url}" alt="Input Image" style="max-width: 100%; border: 1px solid #ccc;" />
        <h2>Typography</h2>
        <p>Here is an example paragraph to demonstrate the typography and spacing.</p>
        <a href="#">This is an example link</a>
        <h2>Buttons</h2>
        <button class="button">Sample Button</button>
    </body>
    </html>
    """
    html_filepath = os.path.join(output_dir, "index.html")
    try:
        with open(html_filepath, "w") as html_file:
            html_file.write(html_content)
        print(f"✅ HTML file saved at {html_filepath}")
    except Exception as e:
        print(f"❌ Error saving HTML file: {e}")
        return

    # Serve the demo directory on a local server
    print("\n🚀 Starting local server to serve the demo folder...")
    os.chdir(output_dir)

    def start_server():
        with HTTPServer(("localhost", 8000), SilentHTTPRequestHandler) as httpd:
            print("🌐 Serving at http://localhost:8000/index.html")
            httpd.serve_forever()

    server_thread = Thread(target=start_server, daemon=True)
    server_thread.start()

    # Open the demo in a browser
    demo_url = "http://localhost:8000/index.html"
    print(f"🌟 Opening the demo in your default browser: {demo_url}")
    webbrowser.open(demo_url)
    input("Demo page up and running. Have fun! Press ENTER to quit ✨")
    print("💖 Goodbye! Thanks for using the demo wizard. See you next time!")


def main():
    """
    Skeleton for CLI argument parsing.
    """
    parser = argparse.ArgumentParser(
        description="Generate CSS stylesheets from images using a vision-capable model with a smile 😊."
    )
    parser.add_argument("image_url", type=str, help="🌄 URL to the input image file.")
    parser.add_argument(
        "-o", "--output", type=str, help="📁 Output file path for saving the generated CSS."
    )
    parser.add_argument(
        "--api-key",
        type=str,
        help=(
            "🔑 Your OpenAI (or compatible) API key."
        ),
    )
    parser.add_argument(
        "--api-host",
        type=str,
        default="https://llm.aihosting.mittwald.de/v1",
        help=(
            "🌎 The API endpoint URL for OpenAI or self-hosted models. "
            "Defaults to 'https://llm.aihosting.mittwald.de/v1'."
        ),
    )
    parser.add_argument(
        "--model",
        type=str,
        default="Devstral-Small-2-24B-Instruct-2512",  # Placeholder default model
        help=(
            "🤖 The model ID to use for generating the CSS. "
            "Defaults to 'Devstral-Small-2-24B-Instruct-2512'."
        ),
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="💡 Run the demo wizard to create an index.html page using the generated CSS.",
    )

    args = parser.parse_args()

    # Generate the stylesheet
    stylesheet = generate_stylesheet(
        image_url=args.image_url,
        api_key=args.api_key,
        api_host=args.api_host,
        model=args.model,
    )

    # Handle saving to file if needed
    if stylesheet and args.output:
        try:
            with open(args.output, "w") as output_file:
                output_file.write(stylesheet)
            print(f"✅ CSS stylesheet successfully saved to '{args.output}'.")
        except Exception as e:
            print(f"❌ Error saving CSS file: {e}")
            return

    # Print to console if no output file is defined
    if stylesheet and not args.demo:
        print("Generated CSS StyleSheet:")
        print("-------------------------")
        print(stylesheet)

    # Run demo wizard if --demo is set
    if stylesheet and args.demo:
        run_demo_wizard(stylesheet, args.image_url)


if __name__ == "__main__":
    main()
