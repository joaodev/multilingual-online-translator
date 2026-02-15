from translator import Translator

if __name__ == "__main__":
    translator = Translator()
    translator.get_inputs()
    translator.validate_inputs()
    print("Translating...")
    translator.translate()
    translator.output()
