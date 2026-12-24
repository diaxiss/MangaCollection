<script setup lang="ts">
import type { BookLookup } from '../interfaces';

const props = defineProps<{
    book: BookLookup
}>();

</script>

<template>
    <div class="book-details">
        <h2>{{ book.title }}</h2>

        <p v-if="book.subtitle">
            {{ book.subtitle }}
        </p>

        <p>
            <b>Authors:</b>
            {{
                book.authors.join(", ")
            }}
        </p>

        <!-- <p>
            <b>ISBN-13:</b>
            {{ book.isbn13 || "N/A" }}
        </p>

        <p>
            <b>ISBN-10:</b>
            {{ book.isbn10 || "N/A" }}
        </p>

        <p>
            <b>Publisher:</b>
            {{ book.publisher || "Unknown" }}
        </p> -->

        <p>
            <b>Published:</b>
            {{ book.published_date || "Unknown" }}
        </p>

        <p>
            <b>Pages:</b>
            {{ book.page_count ?? "Unknown" }}
        </p>

        <p>
            <b>Language:</b>
            {{ book.language || "Unknown" }}
        </p>

        <p v-if="book.description">
            {{ book.description }}
        </p>

        <a
            v-if="book.preview_url"
            :href="book.preview_url"
            target="_blank"
            rel="noopener noreferrer"
        >
            Google Books Preview
        </a>
    </div>
</template>

<style lang="css" scoped src="../styles/BookInfo.css"/>