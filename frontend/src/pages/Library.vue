<script setup lang="ts">
import { onMounted, ref } from 'vue';

import BookResult from '../components/BookResult.vue'
import { getAllBooks } from '../api';
import { type BookLookup } from '../interfaces';

const books = ref<BookLookup[]>([])

onMounted(async() => {
    books.value = await getAllBooks()
})
</script>

<template>
    <h1>Library</h1>
    <div class="books-container">
        <div v-for="book in books">
            <BookResult :book="book"/>
        </div>
    </div>
</template>

<style lang="css" scoped src="../styles/ScrollingList.css"/>