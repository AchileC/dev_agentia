<template>
  <div class="login-container">
    <div class="login-card">
      <div class="login-header">
        <span class="login-icon">📅</span>
        <h1>Agenda IA</h1>
        <p class="login-subtitle">Assistant intelligent de gestion de rendez-vous</p>
      </div>

      <div class="login-roles">
        <h2>Choisissez votre profil</h2>

        <button class="role-card" @click="enterAs('dirigeant')">
          <span class="role-icon">👤</span>
          <div class="role-info">
            <h3>Dirigeant</h3>
            <p>Interface conversationnelle pour gérer vos rendez-vous rapidement</p>
          </div>
          <span class="role-arrow">→</span>
        </button>

        <button class="role-card" @click="enterAs('secretaire')">
          <span class="role-icon">📋</span>
          <div class="role-info">
            <h3>Secrétaire de direction</h3>
            <p>Vue calendrier complète avec gestion des conflits et notifications</p>
          </div>
          <span class="role-arrow">→</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function enterAs(role) {
  router.push(`/${role}`)
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  padding: 2rem;
}

.login-card {
  background: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  max-width: 480px;
  width: 100%;
  overflow: hidden;
}

.login-header {
  text-align: center;
  padding: 2.5rem 2rem 1.5rem;
  background: linear-gradient(135deg, #f8f9fa, #e9ecef);
}

.login-icon {
  font-size: 3rem;
  display: block;
  margin-bottom: 0.5rem;
}

.login-header h1 {
  font-size: 1.8rem;
  font-weight: 700;
  color: var(--text-primary);
}

.login-subtitle {
  color: var(--text-secondary);
  font-size: 0.9rem;
  margin-top: 0.3rem;
}

.login-roles {
  padding: 1.5rem 2rem 2rem;
}

.login-roles h2 {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text-secondary);
  margin-bottom: 1rem;
  text-align: center;
}

.role-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  width: 100%;
  padding: 1.2rem;
  border: 2px solid var(--border);
  border-radius: var(--radius-md);
  background: white;
  cursor: pointer;
  transition: all 0.25s;
  text-align: left;
  margin-bottom: 0.75rem;
}

.role-card:hover {
  border-color: var(--color-primary);
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
}

.role-icon {
  font-size: 2rem;
  flex-shrink: 0;
}

.role-info {
  flex: 1;
}

.role-info h3 {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.2rem;
}

.role-info p {
  font-size: 0.8rem;
  color: var(--text-secondary);
  line-height: 1.4;
}

.role-arrow {
  font-size: 1.3rem;
  color: var(--text-light);
  transition: all 0.2s;
}

.role-card:hover .role-arrow {
  color: var(--color-primary);
  transform: translateX(3px);
}
</style>
