# Hindi Kahani Tools

A small open-source toolkit for Hindi story creators. It helps you prepare story scripts for narration, clean up text that can break Hindi text-to-speech (TTS), and generate episode captions and hashtags for publishing.

कहानी सुनाना आसान है — बस script साफ़ और तैयार होनी चाहिए।

## Features

- **Story script formatting** — keep episode scripts tidy and consistent, with a clear title and readable narration lines.
- **Narration text cleanup** — remove symbols such as `...` and `—` that can make Hindi TTS pause, stumble, or read punctuation aloud.
- **Episode caption and hashtag generation** — build a ready-to-post caption from an episode title and a list of hashtags.
- **Word counting** — quickly check how long a script is before recording or generating narration.

## Installation

Clone the repository:

```bash
git clone https://github.com/harishahampa/hindi-kahani-tools.git
cd hindi-kahani-tools
```

No extra dependencies are required — the tools use only the Python standard library (Python 3.8+).

## Usage

Run the built-in demo:

```bash
python kahani_tools.py
```

Or import the functions in your own script:

```python
from kahani_tools import clean_narration_text, make_caption, count_words

script = "एक समय की बात है... राजा ने कहा — चलो, कहानी शुरू करते हैं।"
print(clean_narration_text(script))
# एक समय की बात है राजा ने कहा चलो, कहानी शुरू करते हैं।

print(make_caption("जादुई जंगल की कहानी", ["HindiKahani", "कहानी", "StoryTime"]))
# जादुई जंगल की कहानी
# #HindiKahani #कहानी #StoryTime

print(count_words(script))
```

## Roadmap

- [ ] Split long scripts into narration-friendly chunks
- [ ] Detect and fix repeated punctuation and extra spaces
- [ ] Generate episode descriptions from a title and summary
- [ ] Add a simple command-line interface for cleaning a whole script file
- [ ] Support more Indian languages

## Contributing

Contributions are welcome! If you create Hindi stories and have an idea that would make scripting, narration, or publishing easier:

1. Fork this repository.
2. Create a branch for your change.
3. Make your change and test it with `python kahani_tools.py`.
4. Open a pull request describing what you changed and why.

धन्यवाद! Thank you for helping Hindi story creators.
