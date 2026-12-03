"""Gera os clipes de voz do Mittens com o seu modelo do Fish Audio.
Rode no SEU computador. A chave fica só aqui, nunca vai para o site nem para o GitHub.

  Windows (PowerShell):  $env:FISH_API_KEY="sua_chave"; python gerar_mittens.py
  Mac/Linux:             FISH_API_KEY=sua_chave python3 gerar_mittens.py

Cria a pasta mittens/ ao lado do index.html. Suba a pasta inteira no GitHub.
"""
import json, os, sys, urllib.request, urllib.error

KEY = os.environ.get("FISH_API_KEY")
if not KEY:
    sys.exit("Defina FISH_API_KEY com a sua chave do Fish Audio.")
VOICE = "4877abd965af4a9abaaaf124e3619115"  # modelo do Mittens

FRASES = {
    "brilliant": ["Miau! Que lance brilhante!", "Miau miau! Um sacrifício genial!"],
    "great": ["Miau! Esse era o único lance!", "Ronron... lance ótimo."],
    "best": ["Miau! O melhor lance da posição.", "Ronron... é esse mesmo."],
    "excellent": ["Miau, quase o melhor lance.", "Ronron, lance excelente."],
    "good": ["Miau, um lance bom.", "Ronron, tudo certo por aqui."],
    "book": ["Miau, isso é teoria de abertura.", "Ronron, lance de livro."],
    "inaccuracy": ["Miau... uma imprecisão.", "Miau? Dava para jogar melhor."],
    "mistake": ["Miau! Isso foi um erro.", "Miau... não foi dessa vez."],
    "miss": ["Miau... você deixou passar uma chance.", "Miau! Tinha algo melhor ali."],
    "blunder": ["Miau!? Um erro grave! Derrubou o copo.", "Miau miau! Isso custou caro."],
}

os.makedirs("mittens", exist_ok=True)
for cls, frases in FRASES.items():
    for i, texto in enumerate(frases):
        req = urllib.request.Request(
            "https://api.fish.audio/v1/tts",
            data=json.dumps({"text": texto, "reference_id": VOICE, "format": "mp3", "mp3_bitrate": 128}).encode(),
            headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                open(f"mittens/{cls}{i}.mp3", "wb").write(r.read())
            print("ok ", f"mittens/{cls}{i}.mp3")
        except urllib.error.HTTPError as e:
            sys.exit(f"Erro {e.code} em {cls}{i}: {e.read().decode()[:200]}")
print("Pronto. Suba a pasta mittens/ junto com o index.html.")
