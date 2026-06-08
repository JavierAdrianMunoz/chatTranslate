from deep_translator import GoogleTranslator


class Translator:

    def __init__(self):
        pass

    def translate(
        self,
        text: str,
        target_language: str
    ) -> str:

        if not text.strip():
            return ""

        try:

            translated = GoogleTranslator(
                source="auto",
                target=target_language
            ).translate(text)

            return translated

        except Exception as ex:

            print(
                f"Error traduciendo: {ex}"
            )

            return text