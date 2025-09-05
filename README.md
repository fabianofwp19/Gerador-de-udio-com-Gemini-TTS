# Gerador de Áudio com Gemini TTS

Um script Python para converter texto em áudio (Text-to-Speech) usando a API do Google Gemini, com controles avançados de velocidade e tom da voz.

Este projeto demonstra como utilizar o modelo TTS (`text-to-speech`) do Google Gemini para gerar arquivos de áudio `.wav` a partir de strings de texto. A principal funcionalidade é o uso de **SSML (Speech Synthesis Markup Language)** para personalizar a fala, permitindo ajustar a velocidade e o tom (grave/agudo) da voz gerada.

---

## 📋 Tabela de Conteúdos

* [Sobre o Projeto](#sobre-o-projeto)
* [Principais Funcionalidades](#principais-funcionalidades)
* [Começando](#começando)
    * [Pré-requisitos](#pré-requisitos)
    * [Instalação](#instalação)
* [Configuração da API](#configuração-da-api)
* [Como Usar](#como-usar)
* [Personalizando o Código](#personalizando-o-código)
* [Licença](#licença)

---

## Sobre o Projeto

Este script foi criado para facilitar a geração de áudio a partir de texto com alta qualidade, aproveitando os recursos da API do Google Gemini. Diferente de uma conversão simples, ele permite um controle refinado sobre a prosódia da voz, tornando o áudio final mais dinâmico e adequado para diversas aplicações, como assistentes virtuais, narração de vídeos ou projetos de acessibilidade.

A personalização é feita através da construção dinâmica de tags SSML, que são enviadas para a API junto com o texto.

---

## Principais Funcionalidades

* **Conversão de Texto em Fala**: Transforma qualquer string de texto em um arquivo de áudio `.wav`.
* **Controle de Velocidade**: Acelere ou desacelere a velocidade da narração.
* **Ajuste de Tom**: Torne a voz mais grave ou mais aguda.
* **Fácil de Usar**: Uma função única encapsula toda a complexidade da API.
* **Seguro**: Projetado para usar variáveis de ambiente, mantendo sua chave de API protegida.

---

## Começando

Siga estas instruções para obter uma cópia do projeto e executá-lo em sua máquina local.

### Pré-requisitos

* **Python 3.7+**
* Uma **Chave de API do Google Gemini**. Você pode obter a sua gratuitamente no [Google AI Studio](https://aistudio.google.com/app/apikey).

### Instalação

1.  **Clone o repositório:**
    ```sh
    git clone [https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git](https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git)
    cd NOME_DO_REPOSITORIO
    ```
    *(Substitua `SEU_USUARIO` e `NOME_DO_REPOSITORIO` pelos seus dados)*

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```sh
    # Criar o ambiente
    python -m venv venv

    # Ativar no Windows
    .\venv\Scripts\activate

    # Ativar no macOS/Linux
    source venv/bin/activate
    ```

3.  **Instale as dependências necessárias:**
    ```sh
    pip install google-generativeai
    ```

---

## Configuração da API

Para que o script funcione, ele precisa da sua chave de API do Google Gemini. A maneira mais segura de configurá-la é através de uma **variável de ambiente**.

**No Linux/macOS:**
```sh
export GOOGLE_API_KEY="SUA_CHAVE_API_AQUI"
```

**No Windows (CMD):**
```sh
set GOOGLE_API_KEY="SUA_CHAVE_API_AQUI"
```

**No Windows (PowerShell):**
```sh
$env:GOOGLE_API_KEY="SUA_CHAVE_API_AQUI"
```

> **Atenção**: Nunca escreva sua chave de API diretamente no código se você pretende compartilhar ou publicar o projeto.

---

## Como Usar

Depois de instalar e configurar sua chave, basta executar o script principal. Supondo que você o salvou como `gerador_audio.py`:

```sh
python gerador_audio.py
```

Por padrão, o script irá gerar três arquivos de áudio na mesma pasta, demonstrando diferentes configurações:
* `audio_normal.wav`: Voz com velocidade e tom padrão.
* `audio_rapido_agudo.wav`: Voz 50% mais rápida e com tom mais agudo.
* `audio_lento_grave.wav`: Voz 25% mais lenta e com tom mais grave.

---

## Personalizando o Código

Para criar seus próprios áudios, edite a seção final do script:

```python
# --- Exemplo de como usar a nova função ---

# Texto que será usado para os exemplos
meu_texto = "Escreva aqui a frase que você deseja converter para áudio."

# Crie suas próprias chamadas à função
gerar_e_salvar_audio(
    texto_simples=meu_texto,
    nome_arquivo="meu_audio_personalizado.wav",
    voz="charon",      # Você pode testar outras vozes da API
    velocidade=1.2,    # 1.2 = 20% mais rápido
    tom=-2.5           # -2.5 = um pouco mais grave
)
```

Você pode modificar os seguintes parâmetros na função `gerar_e_salvar_audio`:

* `texto_simples`: O texto que você quer narrar.
* `nome_arquivo`: O nome do arquivo `.wav` que será criado.
* `velocidade`: `1.0` é normal, `> 1.0` é mais rápido, `< 1.0` é mais lento.
* `tom`: `0.0` é normal, valores positivos são mais agudos, valores negativos são mais graves.

---

## Licença

Distribuído sob a Licença MIT. Veja o arquivo `LICENSE` para mais informações.
