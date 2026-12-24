<script setup lang="ts">
import { addToCollection, removeFromCollection } from "../api.ts";
import type { BookLookup } from "../interfaces";
import BookInfo from "./BookInfo.vue";

const props = defineProps<{
    book: BookLookup;
}>();

async function handleAddToCollection(){
    const status = await addToCollection(props.book.isbn13 as string)
    if (status != 200){
        console.error("Failed to add to collection")
        return
    }
    props.book.owned = true
}
async function handleRemoveFromCollection(){
    const status = await removeFromCollection(props.book.isbn13 as string)
    if (status != 200){
        console.error("Failed to remove from collection")
        return
    }
    props.book.owned = false
}

</script>

<template>
    <div class="book-card">
        <div>
            <img
                v-if="book.cover_url"
                :src="book.cover_url"
                :alt="book.title"
                class="book-cover"
            />
            <div style="display: flex;">
                <button v-if="!book.owned" @click="handleAddToCollection">Add to collection</button>
                <button v-else @click="handleRemoveFromCollection">Remove from collection</button>
            </div>
        </div>

        <BookInfo :book="book" />
    </div>
</template>

<style lang="css" scoped src="../styles/BookResult.css"/>
