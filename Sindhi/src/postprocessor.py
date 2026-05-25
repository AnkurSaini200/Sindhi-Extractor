import re

def clean(text):
    text = text.strip()
    text = re.sub(r'\n{3,}', '\n\n', text)  # remove extra blank lines
    return text