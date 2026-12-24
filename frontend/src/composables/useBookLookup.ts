import { ref } from "vue";
import type { BookLookup } from "../interfaces";
import { fetchBook } from "../api";

export function useBookLookup() {
    const isbn = ref("");
    const book = ref<BookLookup | null>(null);
    const loading = ref(false);
    const error = ref("");

    async function lookupBook(value = isbn.value) {
        if (!value.trim()) return;

        loading.value = true;
        error.value = "";
        book.value = null;

        try {
            book.value = await fetchBook(value);
        } catch (err: unknown) {
            error.value = err instanceof Error
                ? err.message
                : "Something went wrong.";
        } finally {
            loading.value = false;
        }
    }

    function reset() {
        book.value = null;
        isbn.value = "";
        error.value = "";
    }

    return {
        isbn,
        book,
        loading,
        error,
        lookupBook,
        reset
    };
}
