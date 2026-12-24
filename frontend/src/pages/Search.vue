
<script setup lang="ts">
import { ref } from "vue";

import CameraScanner from "../components/CameraScanner.vue";
import BookResult from "../components/BookResult.vue";

import { useBookScanner } from "../composables/useBookScanner.ts";
import { useBookLookup } from "../composables/useBookLookup.ts";
import ISBNSearchBar from "../components/ISBNSearchBar.vue";

const video = ref<HTMLVideoElement>();

const {
    isbn,
    book,
    loading,
    error: lookupError,
    lookupBook,
    reset
} = useBookLookup();

const {scanning,
    error: scannerError,
    startScanner,
    stopScanner
    } = useBookScanner(async (barcode) => {
        isbn.value = barcode;
        await lookupBook(barcode);
        stopScanner();
    });

function handleReset() {
    reset();
    startScanner(video.value as HTMLVideoElement)
}
</script>

<template>

    <div class="scanner-container">

        <h1>ISBN Scanner</h1>

        <CameraScanner
            v-model:video="video"
            :scanning="scanning"
            @start="video && startScanner(video)"
            @stop="stopScanner"
        />

        <ISBNSearchBar
            v-model:isbn="isbn"
            :loading="loading"
            @search="lookupBook()"
        />

        <p v-if="loading">
            Searching for book...
        </p>

        <p v-if="scannerError" class="error">
            {{ scannerError }}
        </p>

        <p v-if="lookupError" class="error">
            {{ lookupError }}
        </p>

        <BookResult
            v-if="book"
            :book="book"
        />

        <button
            v-if="book || lookupError"
            @click="handleReset"
            class="reset-button"
        >
            Scan another book
        </button>

    </div>
</template>

<style lang="css" scoped src="../styles/Search.css"/>
