# from langdetect import detect
from langdetect import detect

text="Programming is tough!"
language=detect(text)
print(f"The detected language is: {language}")