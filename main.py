import argparse
import openai
import os


def generate_stylesheet(image_path, api_key, api_host, model):
    """
    Sends an image to a vision-capable model with a prompt to generate
    a CSS stylesheet including a color palette and accent colors.

    Args:
        image_path (str): Path to the input image file.
        api_key (str): OpenAI (or compatible) API key.
        api_host (str): API host URL for OpenAI or self-hosted model.
        model (str): Model name to use for generation.

    Returns:
        str: Generated CSS stylesheet from the model response.
    """
    try:
        # Set custom API host
        openai.api_base = api_host

        # Open the image file in binary mode
        with open(image_path, "rb") as image_file:
            # Send the image with a crafted prompt to the model
            response = openai.ChatCompletion.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a professional web designer. Analyze the uploaded image, "
                            "identify the primary color palette and accent colors, and generate "
                            "a valid, well-defined CSS stylesheet. Use CSS variables to define the colors, "
                            "and include sample styles for 'body', 'h1', 'h2', 'p', '.button', and 'a'."
                        ),
                    },
                    {
                        "role": "user",
                        "content": "Please create a CSS stylesheet from the attached image.",
                    },
                ],
                files={"image": image_file},
            )

        # Extract and return the CSS stylesheet from the response
        return response['choices'][0]['message']['content']

    except openai.OpenAIError as e:
        print(f"Error during OpenAI API call: {e}")
        return None
    except Exception as e:
        print(f"An error occurred: {e}")
        return None


def main():
    """
    CLI utility for generating CSS stylesheets with color palettes
    and accent colors from an image using OpenAI's or a custom model's API.
    """
    # Set up argparse for CLI parsing
    parser = argparse.ArgumentParser(
        description="Generate CSS stylesheets from images using a vision-capable model."
    )
    parser.add_argument("image_path", type=str, help="Path to the input image file.")
    parser.add_argument(
        "-o",
        "--output",
        type=str,
        help="Output file path to save the generated CSS (optional).",
    )
    parser.add_argument(
        "--api-key",
        type=str,
        help=(
            "Your OpenAI (or compatible) API key. If not provided, "
            "the script will use the OPENAI_API_KEY environment variable."
        ),
    )
    parser.add_argument(
        "--api-host",
        type=str,
        default="https://llm.aihosting.mittwald.de/v1",
        help=(
            "The API host URL for OpenAI or self-hosted models. "
            "Default is 'https://llm.aihosting.mittwald.de/v1'."
        ),
    )
    parser.add_argument(
        "--model",
        type=str,
        default="Devstral-Small-2-24B-Instruct-2512",
        help=(
            "Model name to use for CSS generation. "
            "Default is 'Devstral-Small-2-24B-Instruct-2512'."
        ),
    )

    args = parser.parse_args()

    # Retrieve the API key from the argument or environment variable
    api_key = args.api_key or os.getenv("OPENAI_API_KEY")
    if not api_key:
        print(
            "Error: Please provide an API key using the --api-key argument "
            "or set the OPENAI_API_KEY environment variable."
        )
        return

    # Check if the image file exists
    if not os.path.isfile(args.image_path):
        print(f"Error: The specified file '{args.image_path}' does not exist.")
        return

    # Call the function to generate the stylesheet
    print("Sending image to the model to generate the stylesheet...")
    stylesheet = generate_stylesheet(
        image_path=args.image_path,
        api_key=api_key,
        api_host=args.api_host,
        model=args.model,
    )

    if not stylesheet:
        print("Failed to generate the stylesheet. See error output above.")
        return

    # Output or save the generated CSS
    if args.output:
        try:
            with open(args.output, "w") as output_file:
                output_file.write(stylesheet)
            print(f"Stylesheet saved to '{args.output}'.")
        except Exception as e:
            print(f"Error: Could not save the stylesheet to '{args.output}'. Details: {e}")
    else:
        print("\nGenerated CSS Stylesheet:")
        print("-------------------------")
        print(stylesheet)


if __name__ == "__main__":
    main()