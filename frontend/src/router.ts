import { createRouter, createWebHistory } from "vue-router"
import Search from "./pages/Search.vue"
import Collection from "./pages/Collection.vue"
import Library from "./pages/Library.vue"

const routes = [
    {path: "/", component: Library},
    {path: "/search", component: Search},
    {path: "/collection", component: Collection},
    {path: "/.*", component: Search}
]

export const router = createRouter({
    history: createWebHistory(),
    routes: routes
})