<script setup lang="ts">
defineProps<{
    loading: boolean;
}>();

const isbn = defineModel<string>("isbn", {
    required: true
});

defineEmits<{
    search: [];
}>();
</script>

<template>
    <div class="manual-search">
        <h3>Search by ISBN</h3>

        <div class="input-group">
            <input
                v-model="isbn"
                type="text"
                placeholder="Enter ISBN..."
                @keyup.enter="$emit('search')"
            />

            <button
                @click="$emit('search')"
                :disabled="loading"
            >
                Search
            </button>
        </div>
    </div>
</template>

<style lang="css" scoped src="../styles/ISBNSearchBar.css"/>
