<template>
  <div id="app-root">
    <nav class="app-nav" v-if="$route.name !== 'login'">
      <div class="nav-brand">
        <span class="nav-icon">📅</span>
        <span class="nav-title">Agenda IA</span>
      </div>
      <div class="nav-links">
        <router-link to="/dirigeant" class="nav-link" active-class="active">
          👤 Dirigeant
        </router-link>
        <router-link to="/secretaire" class="nav-link" active-class="active">
          📋 Secrétaire
        </router-link>
      </div>
      <button class="nav-logout" @click="logout">Déconnexion</button>
    </nav>
    <main class="app-main">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function logout() {
  router.push('/')
}
</script>

<style scoped>
.app-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 1.5rem;
  height: 60px;
  background: #1a1a2e;
  color: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.nav-brand {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1.2rem;
  font-weight: 700;
}

.nav-icon {
  font-size: 1.5rem;
}

.nav-links {
  display: flex;
  gap: 0.5rem;
}

.nav-link {
  padding: 0.5rem 1rem;
  border-radius: 8px;
  color: rgba(255, 255, 255, 0.7);
  text-decoration: none;
  font-weight: 500;
  transition: all 0.2s;
}

.nav-link:hover {
  color: white;
  background: rgba(255, 255, 255, 0.1);
}

.nav-link.active {
  color: white;
  background: rgba(255, 255, 255, 0.15);
}

.nav-logout {
  padding: 0.4rem 1rem;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 8px;
  background: transparent;
  color: rgba(255, 255, 255, 0.7);
  cursor: pointer;
  font-size: 0.85rem;
  transition: all 0.2s;
}

.nav-logout:hover {
  background: rgba(255, 255, 255, 0.1);
  color: white;
}

.app-main {
  height: calc(100vh - 60px);
}

.app-nav + .app-main {
  height: calc(100vh - 60px);
}

/* When no nav (login page) */
.app-main:first-child {
  height: 100vh;
}
</style>
