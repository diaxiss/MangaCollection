import { ref, onBeforeUnmount } from "vue";
import { BrowserMultiFormatReader, type IScannerControls } from "@zxing/browser";

export function useBookScanner(
    onBarcodeDetected: (barcode: string) => Promise<void>
) {
    const reader = new BrowserMultiFormatReader();

    const scanning = ref(false);
    const error = ref("");

    let controls: IScannerControls | null = null;
    let processing = false;

    async function startScanner(video: HTMLVideoElement) {
        if (scanning.value || controls) return;

        error.value = "";

        try {
            controls = await reader.decodeFromVideoDevice(
                undefined,
                video,
                async (result) => {
                    if (!result || processing) return;

                    const barcode = result.getText();

                    if (!/^(978|979)\d{10}$/.test(barcode)) {
                        return;
                    }

                    processing = true;

                    try {
                        await onBarcodeDetected(barcode);
                    } finally {
                        processing = false;
                    }
                }
            );

            scanning.value = true;

        } catch (err: unknown) {
            error.value = "Could not start camera: " +
                (err instanceof Error
                    ? err.message
                    : "Unknown error");
        }
    }

    function stopScanner() {
        controls?.stop();
        controls = null;

        scanning.value = false;
        processing = false;
    }

    onBeforeUnmount(stopScanner);

    return {
        scanning,
        error,
        startScanner,
        stopScanner
    };
}
