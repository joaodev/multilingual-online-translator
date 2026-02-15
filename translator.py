import requests
from bs4 import BeautifulSoup
import sys

class Translator:
    def __init__(self):
        self.langs = ["German", "English", "Spanish", "French", "Japanese", "Dutch", "Polish", "Portuguese", "Romanian", "Russian"]
        self.langs_lower = [l.lower() for l in self.langs]

    def get_inputs(self):
        print("Supported languages:", ", ".join(self.langs))
        print("Enter source language:")
        self.source_lang = input().strip().lower()
        print("Enter target language (or 'all' for all languages):")
        self.target_lang_input = input().strip().lower()
        print("Enter word to translate:")
        self.word = input().strip()

    def validate_inputs(self):
        try:
            self.source = self.langs_lower.index(self.source_lang) + 1
        except ValueError:
            print(f"Sorry, the program doesn't support {self.source_lang}")
            sys.exit(1)

        if self.target_lang_input == "all":
            self.targets = [i for i in range(1, 11) if i != self.source]
        else:
            try:
                target = self.langs_lower.index(self.target_lang_input) + 1
                self.targets = [target]
            except ValueError:
                print(f"Sorry, the program doesn't support {self.target_lang_input}")
                sys.exit(1)

    def translate(self):
        self.output_lines = []
        self.connection_error = False

        for targ in self.targets:
            lang_to = self.langs[targ-1].lower()
            target_lang = self.langs[targ-1]

            url = f"https://www.linguee.com/{self.source_lang}-{lang_to}/search?query={self.word}"
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.82 Safari/537.36'}
            response = requests.get(url, headers=headers)

            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "html.parser")

                # Get translations
                translations = []
                for h3 in soup.select("h3.translation_desc"):
                    trans_tag = h3.select_one("span.tag_trans a.dictLink")
                    if trans_tag:
                        translations.append(trans_tag.text.strip())

                # Get examples
                examples = []
                for example_div in soup.select("div.example.line"):
                    src = example_div.select_one("span.tag_s")
                    tgt = example_div.select_one("span.tag_t")
                    if src and tgt:
                        examples.append(src.text.strip())
                        examples.append(tgt.text.strip())

                # Inexact examples
                inexact = soup.select_one("div.example_lines.inexact")
                if inexact:
                    for lemma in inexact.select("div.lemma"):
                        lemma_tag = lemma.select_one("span.tag_lemma a.dictLink")
                        lemma_text = lemma_tag.text.strip() if lemma_tag else None
                        trans_tag = lemma.select_one("span.tag_trans a.dictLink")
                        trans_text = trans_tag.text.strip() if trans_tag else None
                        if lemma_text and trans_text:
                            examples.append(lemma_text)
                            examples.append(trans_text)

                # Limit based on mode
                if len(self.targets) == 1:
                    translations = translations[:5]
                    examples = examples[:10]
                    trans_title = "Translations"
                    ex_title = "Examples"
                else:
                    translations = translations[:1]
                    examples = examples[:2]
                    trans_title = "Translations"
                    ex_title = "Example"

                self.output_lines.append(f"{target_lang} {trans_title}:")
                if translations:
                    for t in translations:
                        self.output_lines.append(t)
                else:
                    self.output_lines.append("No translation found")

                self.output_lines.append(f"{target_lang} {ex_title}:")
                if len(examples) >= 2:
                    for i in range(0, len(examples), 2):
                        self.output_lines.append(examples[i])
                        self.output_lines.append(examples[i+1])
                        if len(self.targets) == 1:
                            self.output_lines.append("")
                else:
                    self.output_lines.append("No example found")

                if len(self.targets) > 1:
                    self.output_lines.append("")  # empty line between sections
            else:
                self.connection_error = True
                break

        if self.connection_error:
            print("Something wrong with your internet connection")
            sys.exit(1)

        # Check if all translations are "No translation found"
        no_translation_count = sum(1 for line in self.output_lines if line == "No translation found")
        if no_translation_count == len(self.targets):
            print(f"Sorry, unable to find {self.word}")
            sys.exit(1)

    def output(self):
        # Print to terminal
        for line in self.output_lines:
            print(line)

        # Save to file
        with open(f"{self.word}.txt", "w") as f:
            f.write("\n".join(self.output_lines))
