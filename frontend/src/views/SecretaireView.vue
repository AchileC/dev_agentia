<template>
  <div class="secretaire-container">
    <!-- Sidebar -->
    <aside class="sidebar">
      <!-- Notifications -->
      <section class="sidebar-section">
        <div class="section-header" @click="toggleNotifications">
          <h3>🔔 Notifications <span v-if="unreadCount" class="notif-badge">{{ unreadCount }}</span></h3>
          <button v-if="unreadCount" class="btn btn-sm btn-outline" @click.stop="markAllRead">
            Tout lire
          </button>
        </div>
        <div class="notifications-list" v-if="showNotifications">
          <div v-if="notifications.length === 0" class="empty-state">
            Aucune notification
          </div>
          <div
            v-for="notif in notifications"
            :key="notif.id"
            :class="['notification-item', { unread: !notif.read }]"
            @click="markRead(notif.id)"
          >
            <span class="notif-icon">
              {{ notif.action === 'created' ? '➕' : notif.action === 'updated' ? '✏️' : notif.action === 'deleted' ? '🗑️' : '✅' }}
            </span>
            <div class="notif-content">
              <p class="notif-message">{{ notif.message }}</p>
              <span class="notif-meta">{{ notif.performedBy }} · {{ formatDate(notif.createdAt) }}</span>
            </div>
          </div>
        </div>
      </section>

      <!-- Tentatifs -->
      <section class="sidebar-section">
        <div class="section-header">
          <h3>⏳ Rendez-vous tentatifs</h3>
        </div>
        <div class="tentatives-list">
          <div v-if="tentatives.length === 0" class="empty-state">
            Aucun rendez-vous tentatif
          </div>
          <div v-for="evt in tentatives" :key="evt.id" class="tentative-item">
            <div class="tentative-info">
              <strong>{{ evt.title }}</strong>
              <span class="tentative-time">
                {{ formatTime(evt.startTime) }} – {{ formatTime(evt.endTime) }}
              </span>
              <span v-if="evt.participantsList?.length" class="tentative-participants">
                {{ evt.participantsList.join(', ') }}
              </span>
            </div>
            <div class="tentative-actions">
              <button class="btn btn-sm btn-success" @click="confirmTentative(evt.id)">✓</button>
              <button class="btn btn-sm btn-danger" @click="deleteTentative(evt.id)">✕</button>
            </div>
          </div>
        </div>
      </section>

      <!-- Ajouter un événement -->
      <section class="sidebar-section">
        <div class="section-header">
          <h3>➕ Nouveau rendez-vous</h3>
        </div>
        <form class="event-form" @submit.prevent="createNewEvent">
          <input v-model="newEvent.title" placeholder="Titre" required class="form-input" />
          <input v-model="newEvent.start_time" type="datetime-local" required class="form-input" />
          <input v-model="newEvent.end_time" type="datetime-local" required class="form-input" />
          <select v-model="newEvent.status" class="form-input">
            <option value="confirmed">Confirmé</option>
            <option value="tentative">Tentatif</option>
          </select>
          <select v-model="newEvent.movability" class="form-input">
            <option value="flexible">Flexible</option>
            <option value="non_deplacable">Non déplaçable</option>
          </select>
          <select v-model="newEvent.type" class="form-input">
            <option value="meeting">Réunion</option>
            <option value="focus">Focus / Travail</option>
            <option value="personal">Personnel</option>
          </select>
          <input v-model="newEvent.location" placeholder="Lieu (optionnel)" class="form-input" />
          <input v-model="newEvent.participants" placeholder="Participants (virgules)" class="form-input" />
          <textarea v-model="newEvent.notes" placeholder="Notes (optionnel)" class="form-input form-textarea"></textarea>

          <!-- Conflict check result -->
          <div v-if="conflictCheck" :class="['conflict-alert', `conflict-${conflictCheck.conflictLevel}`]">
            {{ conflictCheck.message }}
          </div>

          <div class="form-actions">
            <button type="button" class="btn btn-outline" @click="checkConflictsForNew">
              🔍 Vérifier conflits
            </button>
            <button type="submit" class="btn btn-primary">
              Créer
            </button>
          </div>
        </form>
      </section>
    </aside>

    <!-- Calendar -->
    <main class="calendar-main">
      <div class="calendar-header">
        <h2>📅 Agenda du dirigeant</h2>
        <div class="calendar-legend">
          <span class="legend-item"><span class="legend-dot" style="background: var(--color-meeting)"></span> Réunion</span>
          <span class="legend-item"><span class="legend-dot" style="background: var(--color-focus)"></span> Focus</span>
          <span class="legend-item"><span class="legend-dot" style="background: var(--color-personal)"></span> Personnel</span>
          <span class="legend-item"><span class="legend-dot" style="background: var(--color-blocked)"></span> Bloqué</span>
          <span class="legend-item"><span class="legend-dot" style="background: var(--color-tentative); opacity: 0.7"></span> Tentatif</span>
        </div>
      </div>

      <div class="calendar-wrapper">
        <FullCalendar
          ref="calendarRef"
          :options="calendarOptions"
        />
      </div>

      <!-- Event detail modal -->
      <div v-if="selectedEvent" class="modal-overlay" @click="selectedEvent = null">
        <div class="modal-card" @click.stop>
          <div class="modal-header">
            <h3>{{ selectedEvent.title }}</h3>
            <button class="modal-close" @click="selectedEvent = null">✕</button>
          </div>
          <div class="modal-body">
            <div class="detail-row">
              <span class="detail-label">Horaire</span>
              <span>{{ formatTime(selectedEvent.startTime) }} – {{ formatTime(selectedEvent.endTime) }}</span>
            </div>
            <div class="detail-row">
              <span class="detail-label">Statut</span>
              <span :class="['badge', `badge-${selectedEvent.status}`]">{{ selectedEvent.status }}</span>
            </div>
            <div class="detail-row">
              <span class="detail-label">Déplaçabilité</span>
              <span>{{ selectedEvent.movability === 'non_deplacable' ? '🔴 Non déplaçable' : '🟢 Flexible' }}</span>
            </div>
            <div class="detail-row">
              <span class="detail-label">Type</span>
              <span>{{ selectedEvent.type }}</span>
            </div>
            <div class="detail-row" v-if="selectedEvent.location">
              <span class="detail-label">Lieu</span>
              <span>{{ selectedEvent.location }}</span>
            </div>
            <div class="detail-row" v-if="selectedEvent.participantsList?.length">
              <span class="detail-label">Participants</span>
              <span>{{ selectedEvent.participantsList.join(', ') }}</span>
            </div>
            <div class="detail-row">
              <span class="detail-label">Créé par</span>
              <span>{{ selectedEvent.createdBy }}</span>
            </div>
            <div class="detail-row" v-if="selectedEvent.notes">
              <span class="detail-label">Notes</span>
              <span>{{ selectedEvent.notes }}</span>
            </div>
          </div>
          <div class="modal-footer">
            <button class="btn btn-danger btn-sm" @click="deleteSelectedEvent">🗑️ Annuler</button>
            <button
              v-if="selectedEvent.status === 'tentative'"
              class="btn btn-success btn-sm"
              @click="confirmSelectedEvent"
            >
              ✓ Confirmer
            </button>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useQuery, useMutation } from '@urql/vue'
import FullCalendar from '@fullcalendar/vue3'
import dayGridPlugin from '@fullcalendar/daygrid'
import timeGridPlugin from '@fullcalendar/timegrid'
import interactionPlugin from '@fullcalendar/interaction'

import { GET_ALL_EVENTS, GET_PENDING_TENTATIVES, GET_NOTIFICATIONS } from '../graphql/queries.js'
import { CREATE_EVENT, DELETE_EVENT, CONFIRM_TENTATIVE, MARK_NOTIFICATION_READ, MARK_ALL_NOTIFICATIONS_READ } from '../graphql/mutations.js'

// ---- State ----
const showNotifications = ref(true)
const selectedEvent = ref(null)
const conflictCheck = ref(null)
const calendarRef = ref(null)
const allEvents = ref([])
const tentatives = ref([])
const notifications = ref([])

const newEvent = ref({
  title: '',
  start_time: '',
  end_time: '',
  status: 'confirmed',
  movability: 'flexible',
  type: 'meeting',
  slot_type: 'rendez_vous',
  location: '',
  participants: '',
  notes: '',
})

// ---- Computed ----
const unreadCount = computed(() => notifications.value.filter(n => !n.read).length)

// ---- Data fetching ----
async function fetchEvents() {
  try {
    const resp = await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: GET_ALL_EVENTS }),
    })
    const json = await resp.json()
    if (json.data?.allEvents) {
      allEvents.value = json.data.allEvents
    }
  } catch (e) {
    console.error('Erreur fetch events:', e)
  }
}

async function fetchTentatives() {
  try {
    const resp = await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: GET_PENDING_TENTATIVES }),
    })
    const json = await resp.json()
    if (json.data?.pendingTentatives) {
      tentatives.value = json.data.pendingTentatives
    }
  } catch (e) {
    console.error('Erreur fetch tentatives:', e)
  }
}

async function fetchNotifications() {
  try {
    const resp = await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: GET_NOTIFICATIONS,
        variables: { unreadOnly: false },
      }),
    })
    const json = await resp.json()
    if (json.data?.notifications) {
      notifications.value = json.data.notifications
    }
  } catch (e) {
    console.error('Erreur fetch notifications:', e)
  }
}

async function refreshAll() {
  await Promise.all([fetchEvents(), fetchTentatives(), fetchNotifications()])
}

// ---- Calendar ----
function getEventColor(evt) {
  if (evt.status === 'tentative') return { background: '#f39c12', border: '#e67e22', textColor: '#fff' }
  if (evt.slotType === 'protected') return { background: '#9b59b6', border: '#8e44ad', textColor: '#fff' }
  if (evt.slotType === 'unavailable') return { background: '#e74c3c', border: '#c0392b', textColor: '#fff' }
  if (evt.type === 'focus') return { background: '#9b59b6', border: '#8e44ad', textColor: '#fff' }
  if (evt.type === 'personal') return { background: '#1abc9c', border: '#16a085', textColor: '#fff' }
  if (evt.movability === 'non_deplacable') return { background: '#2c3e50', border: '#1a252f', textColor: '#fff' }
  return { background: '#4361ee', border: '#2d45c7', textColor: '#fff' }
}

const calendarOptions = computed(() => ({
  plugins: [dayGridPlugin, timeGridPlugin, interactionPlugin],
  initialView: 'timeGridWeek',
  locale: 'fr',
  headerToolbar: {
    left: 'prev,today,next',
    center: 'title',
    right: 'timeGridDay,timeGridWeek,dayGridMonth',
  },
  buttonText: {
    today: "Aujourd'hui",
    month: 'Mois',
    week: 'Semaine',
    day: 'Jour',
  },
  slotMinTime: '07:00:00',
  slotMaxTime: '20:00:00',
  allDaySlot: false,
  nowIndicator: true,
  height: '100%',
  expandRows: true,
  slotDuration: '00:30:00',
  eventClick: (info) => {
    const found = allEvents.value.find(e => e.id === info.event.id)
    if (found) selectedEvent.value = { ...found }
  },
  events: allEvents.value.map(evt => {
    const colors = getEventColor(evt)
    return {
      id: evt.id,
      title: `${evt.status === 'tentative' ? '⏳ ' : ''}${evt.movability === 'non_deplacable' ? '🔒 ' : ''}${evt.title}`,
      start: evt.startTime,
      end: evt.endTime,
      backgroundColor: colors.background,
      borderColor: colors.border,
      textColor: colors.textColor,
    }
  }),
}))

// ---- Actions ----
async function createNewEvent() {
  const input = {
    title: newEvent.value.title,
    startTime: new Date(newEvent.value.start_time).toISOString(),
    endTime: new Date(newEvent.value.end_time).toISOString(),
    status: newEvent.value.status,
    movability: newEvent.value.movability,
    type: newEvent.value.type,
    slotType: newEvent.value.type === 'focus' ? 'protected' : 'rendez_vous',
    location: newEvent.value.location || null,
    participants: newEvent.value.participants || null,
    createdBy: 'secretaire',
    notes: newEvent.value.notes || null,
  }

  try {
    const resp = await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: CREATE_EVENT,
        variables: { input },
      }),
    })
    const json = await resp.json()
    if (json.data?.createEvent) {
      resetForm()
      conflictCheck.value = null
      await refreshAll()
    }
  } catch (e) {
    console.error('Erreur création:', e)
  }
}

async function checkConflictsForNew() {
  if (!newEvent.value.start_time || !newEvent.value.end_time) {
    conflictCheck.value = { conflictLevel: 'none', message: 'Renseignez les dates pour vérifier.' }
    return
  }
  try {
    const resp = await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: `query { checkConflicts(startTime: "${new Date(newEvent.value.start_time).toISOString()}", endTime: "${new Date(newEvent.value.end_time).toISOString()}") { conflictLevel conflictsWith message } }`,
      }),
    })
    const json = await resp.json()
    conflictCheck.value = json.data?.checkConflicts
  } catch (e) {
    console.error('Erreur check conflits:', e)
  }
}

async function confirmTentative(id) {
  try {
    await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: CONFIRM_TENTATIVE,
        variables: { id },
      }),
    })
    await refreshAll()
  } catch (e) {
    console.error('Erreur confirmation:', e)
  }
}

async function deleteTentative(id) {
  try {
    await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: DELETE_EVENT,
        variables: { id, reason: 'Supprimé par la secrétaire' },
      }),
    })
    await refreshAll()
  } catch (e) {
    console.error('Erreur suppression:', e)
  }
}

async function deleteSelectedEvent() {
  if (!selectedEvent.value) return
  await deleteTentative(selectedEvent.value.id)
  selectedEvent.value = null
}

async function confirmSelectedEvent() {
  if (!selectedEvent.value) return
  await confirmTentative(selectedEvent.value.id)
  selectedEvent.value = null
}

async function markRead(id) {
  try {
    await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query: MARK_NOTIFICATION_READ,
        variables: { id },
      }),
    })
    await fetchNotifications()
  } catch (e) {
    console.error('Erreur mark read:', e)
  }
}

async function markAllRead() {
  try {
    await fetch('/graphql', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: MARK_ALL_NOTIFICATIONS_READ }),
    })
    await fetchNotifications()
  } catch (e) {
    console.error('Erreur mark all read:', e)
  }
}

function toggleNotifications() {
  showNotifications.value = !showNotifications.value
}

function resetForm() {
  newEvent.value = {
    title: '', start_time: '', end_time: '', status: 'confirmed',
    movability: 'flexible', type: 'meeting', slot_type: 'rendez_vous',
    location: '', participants: '', notes: '',
  }
}

// ---- Formatting helpers ----
function formatTime(iso) {
  if (!iso) return ''
  const d = new Date(iso)
  return d.toLocaleString('fr-FR', {
    day: '2-digit', month: '2-digit',
    hour: '2-digit', minute: '2-digit',
  })
}

function formatDate(iso) {
  if (!iso) return ''
  const d = new Date(iso)
  return d.toLocaleString('fr-FR', {
    day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit',
  })
}

// ---- Polling for real-time updates ----
let pollInterval = null

onMounted(async () => {
  await refreshAll()
  // Poll every 5 seconds for new data
  pollInterval = setInterval(refreshAll, 5000)
})

onUnmounted(() => {
  if (pollInterval) clearInterval(pollInterval)
})
</script>

<style scoped>
.secretaire-container {
  display: flex;
  height: 100%;
  overflow: hidden;
}

/* ---- Sidebar ---- */
.sidebar {
  width: 380px;
  background: white;
  border-right: 1px solid var(--border);
  overflow-y: auto;
  flex-shrink: 0;
}

.sidebar-section {
  border-bottom: 1px solid var(--border);
  padding: 1rem;
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 0.75rem;
  cursor: pointer;
}

.section-header h3 {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--text-primary);
  display: flex;
  align-items: center;
  gap: 0.3rem;
}

.notif-badge {
  background: var(--color-danger);
  color: white;
  font-size: 0.7rem;
  padding: 0.1rem 0.4rem;
  border-radius: 50px;
  margin-left: 0.3rem;
}

/* Notifications */
.notifications-list {
  max-height: 200px;
  overflow-y: auto;
}

.notification-item {
  display: flex;
  gap: 0.5rem;
  padding: 0.5rem;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: background 0.2s;
}

.notification-item:hover {
  background: var(--bg-primary);
}

.notification-item.unread {
  background: rgba(67, 97, 238, 0.05);
  border-left: 3px solid var(--color-primary);
}

.notif-icon { font-size: 1.1rem; flex-shrink: 0; margin-top: 2px; }
.notif-content { flex: 1; min-width: 0; }
.notif-message { font-size: 0.82rem; line-height: 1.3; color: var(--text-primary); }
.notif-meta { font-size: 0.7rem; color: var(--text-light); }

.empty-state {
  text-align: center;
  padding: 1rem;
  color: var(--text-light);
  font-size: 0.85rem;
}

/* Tentatives */
.tentatives-list {
  max-height: 200px;
  overflow-y: auto;
}

.tentative-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.5rem;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  margin-bottom: 0.4rem;
  background: rgba(243, 156, 18, 0.05);
}

.tentative-info {
  display: flex;
  flex-direction: column;
  gap: 0.1rem;
  min-width: 0;
}

.tentative-info strong { font-size: 0.85rem; }
.tentative-time { font-size: 0.75rem; color: var(--text-secondary); }
.tentative-participants { font-size: 0.72rem; color: var(--text-light); }

.tentative-actions {
  display: flex;
  gap: 0.3rem;
  flex-shrink: 0;
}

/* Event form */
.event-form {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-input {
  width: 100%;
  padding: 0.5rem 0.7rem;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  font-size: 0.82rem;
  font-family: inherit;
  outline: none;
  transition: border-color 0.2s;
}

.form-input:focus {
  border-color: var(--color-primary);
}

.form-textarea {
  min-height: 60px;
  resize: vertical;
}

.form-actions {
  display: flex;
  gap: 0.5rem;
  justify-content: flex-end;
}

.conflict-alert {
  padding: 0.5rem 0.7rem;
  border-radius: var(--radius-sm);
  font-size: 0.82rem;
  font-weight: 500;
}

.conflict-none {
  background: rgba(46, 204, 113, 0.1);
  color: var(--color-success);
  border: 1px solid rgba(46, 204, 113, 0.3);
}

.conflict-soft {
  background: rgba(243, 156, 18, 0.1);
  color: #c0780a;
  border: 1px solid rgba(243, 156, 18, 0.3);
}

.conflict-hard {
  background: rgba(231, 76, 60, 0.1);
  color: var(--color-danger);
  border: 1px solid rgba(231, 76, 60, 0.3);
}

/* ---- Calendar ---- */
.calendar-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  padding: 1rem;
}

.calendar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
}

.calendar-header h2 {
  font-size: 1.2rem;
  font-weight: 600;
}

.calendar-legend {
  display: flex;
  gap: 1rem;
  font-size: 0.78rem;
  color: var(--text-secondary);
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 0.3rem;
}

.legend-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  display: inline-block;
}

.calendar-wrapper {
  flex: 1;
  overflow: hidden;
}

/* FullCalendar overrides */
:deep(.fc) {
  height: 100% !important;
  font-family: 'Inter', sans-serif;
}

:deep(.fc-header-toolbar) {
  margin-bottom: 0.75rem !important;
}

:deep(.fc-button-primary) {
  background: var(--color-primary) !important;
  border-color: var(--color-primary) !important;
  font-size: 0.82rem !important;
  padding: 0.3rem 0.7rem !important;
}

:deep(.fc-button-primary:not(:disabled):active),
:deep(.fc-button-primary.fc-button-active) {
  background: var(--color-primary-dark) !important;
}

:deep(.fc-event) {
  border-radius: 4px !important;
  font-size: 0.78rem !important;
  padding: 1px 4px !important;
  cursor: pointer;
}

:deep(.fc-timegrid-slot) {
  height: 2.5rem;
}

:deep(.fc-col-header-cell) {
  padding: 0.5rem 0 !important;
  font-size: 0.82rem;
}

:deep(.fc-now-indicator-line) {
  border-color: var(--color-danger) !important;
  border-width: 2px !important;
}

/* ---- Modal ---- */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-card {
  background: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  width: 420px;
  max-width: 90vw;
  max-height: 80vh;
  overflow: hidden;
}

.modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1.2rem 1.5rem;
  border-bottom: 1px solid var(--border);
}

.modal-header h3 {
  font-size: 1.1rem;
  font-weight: 600;
}

.modal-close {
  background: none;
  border: none;
  font-size: 1.2rem;
  cursor: pointer;
  color: var(--text-secondary);
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-close:hover {
  background: var(--bg-primary);
}

.modal-body {
  padding: 1.2rem 1.5rem;
  overflow-y: auto;
}

.detail-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.5rem 0;
  border-bottom: 1px solid rgba(0, 0, 0, 0.05);
  font-size: 0.88rem;
}

.detail-label {
  font-weight: 600;
  color: var(--text-secondary);
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}

.modal-footer {
  display: flex;
  gap: 0.5rem;
  justify-content: flex-end;
  padding: 1rem 1.5rem;
  border-top: 1px solid var(--border);
}
</style>
