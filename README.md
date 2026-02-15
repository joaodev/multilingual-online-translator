# Multilingual Online Translator

A simple Python script to translate words between multiple languages using Linguee as the data source.

## Features

- Supports translations between: German, English, Spanish, French, Japanese, Dutch, Polish, Portuguese, Romanian, Russian.
- Interactive prompts for source language, target language (or 'all' for all languages), and the word to translate.
- Fetches direct translations and example sentences from Linguee.
- Outputs results to the terminal and saves them to a text file named after the translated word.

## Requirements

- Python 3.x
- Dependencies: `requests`, `beautifulsoup4`

Install the required packages using:

```bash
pip install -r requirements.txt
```

## Usage

1. Ensure you have Python and the dependencies installed.
2. Run the script:

```bash
python main.py
```

3. Follow the on-screen prompts:
   - Enter the source language (e.g., english).
   - Enter the target language (e.g., german) or 'all' for translations to all supported languages.
   - Enter the word to translate.
4. The script will display "Translating..." and then show the results.
5. Results are also saved to a file like `hello.txt` (based on the word entered).

## Project Structure

- `main.py`: The entry point that runs the translator.
- `translator.py`: Contains the `Translator` class with methods for input handling, validation, translation, and output.
- `requirements.txt`: Lists the Python dependencies.
- `.gitignore`: Standard Python gitignore file.

## Notes

- The script relies on web scraping Linguee, so ensure you have an internet connection.
- Translations are limited to the first few results for brevity.
- If no translation is found, an appropriate message is displayed.

## License

This project is for educational purposes. Please respect Linguee's terms of service.
