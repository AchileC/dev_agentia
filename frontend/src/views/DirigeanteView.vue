<template>
  <div class="chat-container">
    <!-- Messages -->
    <div class="chat-messages" ref="messagesContainer">
      <div class="chat-welcome" v-if="messages.length === 0">
        <span class="welcome-icon">🤖</span>
        <h2>Bonjour !</h2>
        <p>Je suis ton assistant agenda. Que puis-je faire pour toi ?</p>
        <div class="quick-actions">
          <button class="quick-btn" @click="sendQuick('C\'est quoi mon prochain rendez-vous ?')">
            📅 Prochain RDV
          </button>
          <button class="quick-btn" @click="sendQuick('Comment est ma journée ?')">
            🗓️ Résumé journée
          </button>
          <button class="quick-btn" @click="sendQuick('Est-ce que je suis dispo demain matin ?')">
            🔍 Vérifier dispo
          </button>
          <button class="quick-btn" @click="sendQuick('Quels sont mes rendez-vous tentatifs ?')">
            ⏳ Tentatifs
          </button>
        </div>
      </div>

      <div
        v-for="(msg, i) in messages"
        :key="i"
        :class="['message', `message-${msg.role}`]"
      >
        <div class="message-avatar">
          {{ msg.role === 'user' ? '👤' : '🤖' }}
        </div>
        <div class="message-content">
          <div class="message-bubble" v-html="formatMessage(msg.content)"></div>
          <span class="message-time">{{ msg.time }}</span>
        </div>
      </div>

      <div v-if="isLoading" class="message message-assistant">
        <div class="message-avatar">🤖</div>
        <div class="message-content">
          <div class="message-bubble typing">
            <span class="dot"></span>
            <span class="dot"></span>
            <span class="dot"></span>
          </div>
        </div>
      </div>
    </div>

    <!-- Input -->
    <div class="chat-input-area">
      <div class="chat-input-wrapper">
        <input
          v-model="userInput"
          @keyup.enter="sendMessage"
          :disabled="isLoading"
          placeholder="Ex : Ajoute un rendez-vous avec Martin demain à 14h..."
          class="chat-input"
          ref="inputField"
        />
        <button
          @click="sendMessage"
          :disabled="isLoading || !userInput.trim()"
          class="chat-send-btn"
        >
          <svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor">
            <path d="M2.01 21L23 12 2.01 3 2 10l15 2-15 2z"/>
          </svg>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'

const messages = ref([])
const userInput = ref('')
const isLoading = ref(false)
const messagesContainer = ref(null)
const inputField = ref(null)

const sessionId = `session_${Date.now()}`

function formatTime() {
  return new Date().toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' })
}

function formatMessage(content) {
  if (!content) return ''
  // Simple markdown-like formatting
  return content
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\n/g, '<br>')
    .replace(/• /g, '&bull; ')
    .replace(/⚠️/g, '<span class="emoji-warning">⚠️</span>')
    .replace(/✅/g, '<span class="emoji-success">✅</span>')
    .replace(/❌/g, '<span class="emoji-danger">❌</span>')
}

async function scrollToBottom() {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

async function sendMessage() {
  const text = userInput.value.trim()
  if (!text || isLoading.value) return

  messages.value.push({
    role: 'user',
    content: text,
    time: formatTime(),
  })

  userInput.value = ''
  isLoading.value = true
  await scrollToBottom()

  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: text,
        session_id: sessionId,
      }),
    })

    if (!response.ok) {
      throw new Error(`Erreur serveur : ${response.status}`)
    }

    const data = await response.json()
    messages.value.push({
      role: 'assistant',
      content: data.response,
      time: formatTime(),
    })
  } catch (err) {
    messages.value.push({
      role: 'assistant',
      content: `❌ Erreur de communication avec l'assistant : ${err.message}. Vérifie que le serveur backend est lancé et que le modèle Ollama est disponible.`,
      time: formatTime(),
    })
  } finally {
    isLoading.value = false
    await scrollToBottom()
    inputField.value?.focus()
  }
}

function sendQuick(text) {
  userInput.value = text
  sendMessage()
}

onMounted(() => {
  inputField.value?.focus()
})
</script>

<style scoped>
.chat-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: var(--bg-primary);
}

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

/* Welcome */
.chat-welcome {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  flex: 1;
  padding: 2rem;
}

.welcome-icon {
  font-size: 3.5rem;
  margin-bottom: 1rem;
}

.chat-welcome h2 {
  font-size: 1.5rem;
  color: var(--text-primary);
  margin-bottom: 0.5rem;
}

.chat-welcome p {
  color: var(--text-secondary);
  margin-bottom: 1.5rem;
}

.quick-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  justify-content: center;
  max-width: 500px;
}

.quick-btn {
  padding: 0.6rem 1rem;
  border: 1px solid var(--border);
  border-radius: 50px;
  background: white;
  color: var(--text-primary);
  cursor: pointer;
  font-size: 0.85rem;
  transition: all 0.2s;
  white-space: nowrap;
}

.quick-btn:hover {
  border-color: var(--color-primary);
  background: rgba(67, 97, 238, 0.05);
  color: var(--color-primary);
}

/* Messages */
.message {
  display: flex;
  gap: 0.75rem;
  max-width: 80%;
  animation: fadeIn 0.3s ease;
}

.message-user {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-assistant {
  align-self: flex-start;
}

.message-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  flex-shrink: 0;
  background: var(--bg-primary);
  border: 1px solid var(--border);
}

.message-content {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}

.message-user .message-content {
  align-items: flex-end;
}

.message-bubble {
  padding: 0.8rem 1.1rem;
  border-radius: var(--radius-md);
  line-height: 1.5;
  font-size: 0.9rem;
  word-break: break-word;
}

.message-user .message-bubble {
  background: var(--color-primary);
  color: white;
  border-bottom-right-radius: 4px;
}

.message-assistant .message-bubble {
  background: white;
  color: var(--text-primary);
  border: 1px solid var(--border);
  border-bottom-left-radius: 4px;
  box-shadow: var(--shadow-sm);
}

.message-time {
  font-size: 0.7rem;
  color: var(--text-light);
  padding: 0 0.3rem;
}

/* Typing indicator */
.typing {
  display: flex;
  gap: 4px;
  padding: 1rem 1.2rem;
}

.dot {
  width: 8px;
  height: 8px;
  background: var(--text-light);
  border-radius: 50%;
  animation: bounce 1.4s infinite ease-in-out;
}

.dot:nth-child(2) { animation-delay: 0.2s; }
.dot:nth-child(3) { animation-delay: 0.4s; }

@keyframes bounce {
  0%, 80%, 100% { transform: translateY(0); }
  40% { transform: translateY(-8px); }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Input area */
.chat-input-area {
  padding: 1rem 1.5rem 1.5rem;
  background: white;
  border-top: 1px solid var(--border);
}

.chat-input-wrapper {
  display: flex;
  gap: 0.5rem;
  max-width: 800px;
  margin: 0 auto;
}

.chat-input {
  flex: 1;
  padding: 0.8rem 1.2rem;
  border: 2px solid var(--border);
  border-radius: 50px;
  font-size: 0.9rem;
  outline: none;
  transition: border-color 0.2s;
  font-family: inherit;
}

.chat-input:focus {
  border-color: var(--color-primary);
}

.chat-input::placeholder {
  color: var(--text-light);
}

.chat-send-btn {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  border: none;
  background: var(--color-primary);
  color: white;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  flex-shrink: 0;
}

.chat-send-btn:hover:not(:disabled) {
  background: var(--color-primary-dark);
  transform: scale(1.05);
}

.chat-send-btn:disabled {
  background: var(--text-light);
  cursor: not-allowed;
}

/* Emoji styles */
:deep(.emoji-warning) { font-size: 1.1em; }
:deep(.emoji-success) { font-size: 1.1em; }
:deep(.emoji-danger) { font-size: 1.1em; }
</style>
