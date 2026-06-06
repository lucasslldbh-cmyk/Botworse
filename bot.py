import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Configurações do seu bot e canal
API_TOKEN = '8835831948:AAF1Fc5j8UiJzNk16xQGibmzFrHUZTuZQZU'
CHANNEL_ID = '@devildomainlmn' 

bot = telebot.TeleBot(API_TOKEN)

# Função para verificar se o usuário está no canal
def verificar_inscricao(user_id):
    try:
        member = bot.get_chat_member(CHANNEL_ID, user_id)
        if member.status in ['creator', 'administrator', 'member']:
            return True
        return False
    except Exception as e:
        print(f"Erro ao verificar canal: {e}")
        return False

# Gatilho para o comando /start (quando clicam no link azul)
@bot.message_handler(commands=['start'])
def handle_start(message):
    userId = message.from_user.id
    texto_comando = message.text.split()
    
    if len(texto_comando) > 1:
        arquivo_id = texto_comando[1]
        
        if verificar_inscricao(userId):
            bot.send_message(userId, "Obrigado por fazer parte do canal! Aqui está o seu arquivo do Alight Motion:")
            enviar_arquivo(userId, arquivo_id)
        else:
            markup = InlineKeyboardMarkup()
            btn_canal = InlineKeyboardButton("📢 Entrar no Canal", url=f"https://t.me/{CHANNEL_ID.replace('@', '')}")
            btn_verificar = InlineKeyboardButton("✅ Já entrei! Liberar arquivo", callback_data=f"check_{arquivo_id}")
            markup.add(btn_canal)
            markup.add(btn_verificar)
            
            bot.send_message(userId, "Para baixar o arquivo XML, você precisa entrar no nosso canal primeiro!", reply_markup=markup)
    else:
        bot.send_message(userId, "Olá! Use um link válido para resgatar seu arquivo XML do Alight Motion.")

# Trata o clique no botão "Já entrei!"
@bot.callback_query_handler(func=lambda call: call.data.startswith('check_'))
def callback_verificar(call):
    userId = call.from_user.id
    arquivo_id = call.data.split('_')[1]
    
    if verificar_inscricao(userId):
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.send_message(userId, "Inscrição confirmada! Aqui está seu arquivo:")
        enviar_arquivo(userId, arquivo_id)
    else:
        bot.answer_callback_query(call.id, "❌ Você ainda não entrou no canal. Por favor, entre e tente novamente.", show_alert=True)

# Função para enviar o arquivo XML específico
def enviar_arquivo(user_id, arquivo_id):
    try:
        # Abre e envia o arquivo com o nome exato que você informou
        with open("DOC-20260606-WA0094.xml", "rb") as file:
            bot.send_document(user_id, file)
    except Exception as e:
        bot.send_message(user_id, f"Erro ao enviar o arquivo.
