import asyncio
import edge_tts
import subprocess

ENGLISH_VOICE = "en-US-GuyNeural"
TAMIL_VOICE = "ta-IN-ValluvarNeural"

async def generate_voice(text):
    # Detect Tamil characters
    is_tamil = any(
        "\u0B80" <= char <= "\u0BFF"
        for char in text
    )

    voice = TAMIL_VOICE if is_tamil else ENGLISH_VOICE

    communicate = edge_tts.Communicate(
        text,
        voice,
        rate="+5%",
        pitch="+0Hz"
    )

    output_file = "mochi_speech.mp3"

    await communicate.save(output_file)

    subprocess.run(
        ["afplay", output_file],
        check=False
    )

def speak(text):
    asyncio.run(generate_voice(text))
