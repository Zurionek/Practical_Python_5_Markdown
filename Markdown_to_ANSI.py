"""Simple converter of some markdown functions to ANSI"""
import re

def markdown_to_ansi(md_text):
    """
    Simple converter md -> ANSI
    Function can convert:
    1)**bold**
    2)*italic*
    3)`reverse_colors`
    """
    styles = {
        "reset": "\x1b[0m",
        "bold": "\x1b[1m",
        "italic": "\x1b[3m",
        "code": "\x1b[7m"
    }

    #Bold - **text**:
    md_text = re.sub(r'\*\*(.*?)\*\*', lambda m: f"{styles['bold']}{m.group(1)}{styles['reset']}", md_text)

    #Italic - *text*:
    md_text = re.sub(r'\*(.*?)\*', lambda m: f"{styles['italic']}{m.group(1)}{styles['reset']}", md_text)

    #Reverse color - `text`:
    md_text = re.sub(r'`(.*?)`', lambda m: f"{styles['code']}{m.group(1)}{styles['reset']}", md_text)

    return md_text

markdown_sample = "This is **bold text**, this is *italic text* and this is `reversed colors`"

ansi_output = markdown_to_ansi(markdown_sample)

print(ansi_output)