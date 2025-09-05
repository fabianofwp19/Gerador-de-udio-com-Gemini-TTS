# Importa as bibliotecas necessárias
from google import genai
from google.genai import types
import wave
import os
import html # Importamos a biblioteca html para escapar caracteres especiais

# --- Bloco de Configuração Inicial ---
# Garante que a chave da API está configurada no seu ambiente
# Se não estiver, descomente a linha abaixo e insira sua chave
# os.environ["GOOGLE_API_KEY"] = "SUA_CHAVE_API_AQUI"

try:
    # Inicializa o cliente usando a chave da API
    client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
except AttributeError:
    print("ERRO: A variável de ambiente GOOGLE_API_KEY não foi encontrada.")
    print("Por favor, configure a chave da API para continuar.")
    exit()

# --- Funções Auxiliares ---

def save_wave(filename, pcm, channels=1, rate=24000, sample_width=2):
    """
    Salva os dados de áudio brutos (PCM) em um arquivo no formato WAV.
    """
    with wave.open(filename, "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(sample_width)
        wf.setframerate(rate)
        wf.writeframes(pcm)
    print(f"Áudio salvo com sucesso em '{filename}'")

def gerar_e_salvar_audio(texto_simples, nome_arquivo, voz="charon", velocidade=1.0, tom=0.0):
    """
    Gera áudio a partir de um texto usando SSML para controlar velocidade e tom,
    e o salva em um arquivo WAV.

    Args:
        texto_simples (str): O texto que será convertido em fala.
        nome_arquivo (str): O nome do arquivo WAV a ser criado.
        voz (str): O nome da voz pré-definida a ser usada (ex: 'charon', 'calypso').
        velocidade (float): A velocidade da fala. 1.0 é normal.
        tom (float): O tom da voz em semitons. 0.0 é normal.
    """
    print(f"\nGerando áudio para '{nome_arquivo}' com velocidade={velocidade} e tom={tom}...")

    # --- A MÁGICA DO SSML ACONTECE AQUI ---
    
    # 1. Converte os valores numéricos para o formato que o SSML espera.
    taxa_ssml = f"{int(velocidade * 100)}%"  # Ex: 1.5 -> "150%"
    tom_ssml = f"{tom:+.1f}st"              # Ex: 4.0 -> "+4.0st", -2.0 -> "-2.0st"

    # 2. Escapa caracteres especiais no texto para evitar erros de XML/SSML
    texto_escapado = html.escape(texto_simples)

    # 3. Monta a string SSML final.
    texto_ssml = f'<speak><prosody rate="{taxa_ssml}" pitch="{tom_ssml}">{texto_escapado}</prosody></speak>'
    
    # --- FIM DA CONSTRUÇÃO DO SSML ---
    
    try:
        # Faz a requisição para a API do Gemini, agora passando o texto em SSML
        response = client.models.generate_content(
            model="gemini-2.5-flash-preview-tts",
            # A única mudança na chamada é aqui: passamos a string SSML
            contents=texto_ssml, 
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                # A configuração de fala volta a ser simples, sem os parâmetros extras
                speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(
                            voice_name=voz
                        )
                    )
                ),
            ),
        )

        # Extrai os dados de áudio da resposta
        audio_data = response.candidates[0].content.parts[0].inline_data.data

        # Salva os dados no arquivo WAV
        save_wave(nome_arquivo, audio_data)

    except Exception as e:
        print(f"Ocorreu um erro ao gerar o áudio para '{nome_arquivo}': {e}")


# --- Exemplo de como usar a nova função ---

# Texto que será usado para todos os exemplos
meu_texto = "O neodímio está nos ímãs supercompactos dos alto-falantes e motores táteis do iPhone."

# Exemplo 1: Voz normal (sem alterações)
gerar_e_salvar_audio(
    texto_simples=meu_texto,
    nome_arquivo="audio_normal.wav",
    voz="charon",
    velocidade=1.0,
    tom=0.0
)

# Exemplo 2: Voz mais rápida e aguda
gerar_e_salvar_audio(
    texto_simples=meu_texto,
    nome_arquivo="audio_rapido_agudo.wav",
    voz="charon",
    velocidade=1.5, # 50% mais rápido
    tom=4.0        # Tom 4 semitons mais agudo
)

# Exemplo 3: Voz mais lenta e grave
gerar_e_salvar_audio(
    texto_simples=meu_texto,
    nome_arquivo="audio_lento_grave.wav",
    voz="charon",
    velocidade=0.75, # 25% mais lento
    tom=-4.0       # Tom 4 semitons mais grave
)