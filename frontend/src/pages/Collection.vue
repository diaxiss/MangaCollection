<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { getCollection } from '../api.ts'
import type { BookLookup } from '../interfaces';
import BookResult from '../components/BookResult.vue';

const collection = ref<BookLookup[]>([])

onMounted(async() => {
    collection.value = await getCollection()
    console.log(collection.value)
})
</script>
<template>
    <h1>Collection</h1>
    <div v-if="collection.length !== 0" class="books-container">
        <div v-for="book in collection">
            <BookResult 
                v-if="book.owned===true"
                :book="book"/>
        </div>
    </div>
    <h3 v-else>
        Your collection is empty...
    </h3>
</template>

<style lang="css" scoped src="../styles/ScrollingList.css"/>