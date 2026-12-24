<script setup lang="ts">
defineProps<{
    scanning: boolean;
}>();

defineEmits<{
    start: [];
    stop: [];
}>();

const video = defineModel<HTMLVideoElement | undefined>("video");
</script>

<template>
    <div class="camera-container">
        <video
            ref="video"
            autoplay
            muted
            playsinline
            v-show="scanning"
        />

        <div v-if="!scanning" class="camera-placeholder">
            Camera is stopped
        </div>
    </div>

    <div class="actions">
        <button
            v-if="!scanning"
            @click="$emit('start')"
        >
            Start scanner
        </button>

        <button
            v-else
            @click="$emit('stop')"
        >
            Stop scanner
        </button>
    </div>
</template>

<style lang="css" scoped src="../styles/CameraScanner.css"/>