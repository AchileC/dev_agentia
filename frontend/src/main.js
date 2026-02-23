import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import urql, { cacheExchange, fetchExchange } from '@urql/vue'
import App from './App.vue'
import './assets/main.css'

// Routes
import LoginView from './views/LoginView.vue'
import DirigeanteView from './views/DirigeanteView.vue'
import SecretaireView from './views/SecretaireView.vue'

const routes = [
  { path: '/', name: 'login', component: LoginView },
  { path: '/dirigeant', name: 'dirigeant', component: DirigeanteView },
  { path: '/secretaire', name: 'secretaire', component: SecretaireView },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

const app = createApp(App)

app.use(router)
app.use(urql, {
  url: '/graphql',
  exchanges: [cacheExchange, fetchExchange],
})

app.mount('#app')
