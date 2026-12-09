import tiktoken
enc = tiktoken.get_encoding("cl100k_base")

sentences = [
    "Hello, I am a student at ABES EC.",
    "Artificial intelligence is changing the world.",
    "मैं एबीईएस इंजीनियरिंग कॉलेज में पढ़ता हूँ।",
    "Mujhe kal college jana hai",
]

for s in sentences:
    print(len(s.split()), "words,", len(enc.encode(s)), "tokens")
