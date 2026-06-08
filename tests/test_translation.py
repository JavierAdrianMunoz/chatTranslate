import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from translation.translator import Translator


def main():

    translator = Translator()

    result = translator.translate(
        "Hello everyone, my name is ChatTranslate and I am a translation application.",
        "es"
    )

    print(result)


if __name__ == "__main__":
    main()