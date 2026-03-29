# 🌸 BBS AFK Farm Bot

Bot de farm automático para as **Story Quests** do jogo mobile **Bleach Brave Souls**, rodando via ADB no Linux com reconhecimento de imagem por OpenCV.

---

## ⚙️ Como funciona

O bot tira screenshots do celular via ADB e usa template matching (OpenCV) para identificar botões na tela. Quando encontrado, envia um tap automático para o dispositivo. O ciclo se repete indefinidamente.

**Fluxo do loop:**
```
Start Quest → [combate automático] → Skip Cutscene (se houver) → Tap Screen → Next Quest → ...
```

---

## 📋 Requisitos

- Linux (testado no Fedora 43)
- Python 3.8+
- Celular Android com **Depuração USB** ativada
- Cabo USB
- Bleach Brave Souls instalado no celular

---

## 📦 Instalação

**1. Clone o repositório:**
```bash
git clone https://github.com/seu-usuario/bbs-afk-bot.git
cd bbs-afk-bot
```

**2. Instale as dependências Python:**
```bash
pip install opencv-python pillow numpy
```

**3. Instale o ADB:**
```bash
# Fedora
sudo dnf install android-tools -y

# Ubuntu/Debian
sudo apt install adb -y
```

**4. Conecte o celular e autorize a depuração:**
```bash
adb devices
# Aceite o popup de autorização que aparecer no celular
```

---

## 🖼️ Capturando os templates

Antes de rodar o bot, você precisa capturar os botões como imagens de referência. Para cada botão, navegue até a tela correspondente no jogo e rode:

```bash
# Tira screenshot da tela atual
adb -s SEU_DEVICE_ID exec-out screencap -p > screen.png

# Abre o recortador interativo
python3 crop_template.py screen.png assets/NOME_DO_BOTAO.png
```

Na janela que abrir, **clique e arraste** em volta do botão e confirme com **ENTER**.

**Botões necessários:**

| Arquivo | Quando capturar |
|---|---|
| `assets/prepare_quest.png` | Tela de preparação da quest |
| `assets/start_quest.png` | Tela com botão Start Quest visível |
| `assets/skip_button.png` | Durante uma cutscene |
| `assets/tap_screen.png` | Tela de resultado pós-combate |
| `assets/next_quest.png` | Tela com botão Next Quest visível |

---

## 🚀 Uso

**1. Descubra o ID do seu dispositivo:**
```bash
adb devices
```

**2. Edite o `farmbot.py` e coloque seu device ID:**
```python
DEVICE = "SEU_DEVICE_ID"
```

**3. Deixe o jogo aberto na tela de seleção de quest e rode:**
```bash
python3 farmbot.py
```

**4. Para parar o bot:**
```
CTRL + C
```

---

## 🗂️ Estrutura do projeto

```
bbs-afk-bot/
├── farmbot.py          # Bot principal
├── crop_template.py    # Utilitário para recortar templates
├── assets/
│   ├── prepare_quest.png
│   ├── start_quest.png
│   ├── skip_button.png
│   ├── tap_screen.png
│   └── next_quest.png
└── README.md
```

---

## 🔧 Configuração

No topo do `farmbot.py` você pode ajustar os thresholds de reconhecimento caso o bot esteja com falsos positivos ou não reconhecendo algum botão:

```python
# Aumente para ser mais exigente (evita falsos positivos)
# Diminua se o bot não estiver reconhecendo o botão
tap_if_found(screen, ASSETS["skip"], "Skip Cutscene", threshold=0.85)
```

---

## 📡 Espelhando a tela (opcional)

Para monitorar o bot em tempo real no Linux, use o scrcpy:

```bash
scrcpy -s SEU_DEVICE_ID
```

---

## ⚠️ Aviso

Este projeto é de uso pessoal e educacional. O uso de bots pode violar os termos de serviço do jogo. Use por sua conta e risco.
