<script setup lang="ts">
import { computed, inject, nextTick, ref, shallowRef, watch } from 'vue'

import type { ScreenshotInput } from '@/api/intake/intakeTypes'
import FormField from '@/components/shared/FormField.vue'
import { i18nKey } from '@/i18n/createDevopsI18n'
import type { MaskArea } from '@/screenshot/maskPixels'
import { maskScreenshot } from '@/screenshot/maskScreenshot'

export interface MaskerChange {
  screenshot: ScreenshotInput | null
  pending: boolean
}

const emit = defineEmits<{ (event: 'change', value: MaskerChange): void }>()

const i18n = inject(i18nKey)
const t = (key: string, params?: Record<string, string | number>): string => (i18n ? i18n.t(key, params) : key)

const file = shallowRef<File | null>(null)
const bitmap = shallowRef<ImageBitmap | null>(null)
const canvas = ref<HTMLCanvasElement | null>(null)
const areas = ref<MaskArea[]>([])
const drag = ref<MaskArea | null>(null)
const unreadable = ref(false)
const ready = ref(false)
let origin: { x: number; y: number } | null = null
let generation = 0

const statusText = computed(() => {
  if (unreadable.value) return t('intake.screenshot.unreadable')
  if (!bitmap.value) return ''
  if (!ready.value) return t('intake.screenshot.preparing')
  return areas.value.length > 0 ? t('intake.screenshot.attached') : t('intake.screenshot.attachedNoArea')
})

function draw(): void {
  const element = canvas.value
  const image = bitmap.value
  const context = element?.getContext('2d')
  if (!element || !image || !context) return
  context.drawImage(image, 0, 0)
  context.fillStyle = '#000000'
  for (const area of drag.value ? [...areas.value, drag.value] : areas.value) {
    context.fillRect(area.x, area.y, area.width, area.height)
  }
}

function toImagePoint(event: PointerEvent): { x: number; y: number } {
  const element = canvas.value
  if (!element) return { x: 0, y: 0 }
  const box = element.getBoundingClientRect()
  const x = ((event.clientX - box.left) * element.width) / box.width
  const y = ((event.clientY - box.top) * element.height) / box.height
  return {
    x: Math.min(element.width, Math.max(0, Math.round(x))),
    y: Math.min(element.height, Math.max(0, Math.round(y))),
  }
}

function areaBetween(from: { x: number; y: number }, to: { x: number; y: number }): MaskArea {
  return { x: Math.min(from.x, to.x), y: Math.min(from.y, to.y), width: Math.abs(to.x - from.x), height: Math.abs(to.y - from.y) }
}

function onPointerDown(event: PointerEvent): void {
  if (!bitmap.value) return
  canvas.value?.setPointerCapture(event.pointerId)
  origin = toImagePoint(event)
  drag.value = areaBetween(origin, origin)
}

function onPointerMove(event: PointerEvent): void {
  if (origin) drag.value = areaBetween(origin, toImagePoint(event))
}

function onPointerUp(event: PointerEvent): void {
  if (!origin) return
  const area = areaBetween(origin, toImagePoint(event))
  origin = null
  drag.value = null
  if (area.width > 0 && area.height > 0) areas.value = [...areas.value, area]
}

function removeArea(index: number): void {
  areas.value = areas.value.filter((_, position) => position !== index)
}

function clear(): void {
  bitmap.value?.close()
  bitmap.value = null
  file.value = null
  areas.value = []
  drag.value = null
  origin = null
}

async function publish(): Promise<void> {
  generation += 1
  const mine = generation
  const source = file.value
  if (!source || !bitmap.value) {
    ready.value = false
    emit('change', { screenshot: null, pending: false })
    return
  }
  ready.value = false
  emit('change', { screenshot: null, pending: true })
  const regions = areas.value.map((area) => ({
    x_px: area.x,
    y_px: area.y,
    width_px: area.width,
    height_px: area.height,
  }))
  try {
    const image = await maskScreenshot(source, [...areas.value])
    if (mine !== generation) return
    ready.value = true
    emit('change', { screenshot: { image, regions }, pending: false })
  } catch {
    if (mine !== generation) return
    unreadable.value = true
    emit('change', { screenshot: null, pending: false })
  }
}

async function onFile(event: Event): Promise<void> {
  const input = event.target as HTMLInputElement
  const chosen = input.files?.[0] ?? null
  clear()
  unreadable.value = false
  if (!chosen) {
    await publish()
    return
  }
  try {
    bitmap.value = await createImageBitmap(chosen)
    file.value = chosen
  } catch {
    unreadable.value = true
    input.value = ''
    await publish()
    return
  }
  await nextTick()
  draw()
  await publish()
}

async function removeFile(): Promise<void> {
  clear()
  unreadable.value = false
  await publish()
}

watch([areas, drag], () => draw(), { flush: 'post', deep: true })
watch(areas, () => void publish(), { deep: true })
</script>

<template>
  <div class="masker">
    <FormField
      id="screenshot-file"
      :label="t('intake.screenshot.add')"
      :help="t('intake.screenshot.help')"
    >
      <template #default="{ id, describedby }">
        <input
          :id="id"
          type="file"
          accept="image/*"
          :aria-describedby="describedby"
          @change="onFile"
        >
      </template>
    </FormField>
    <template v-if="bitmap">
      <canvas
        ref="canvas"
        class="masker__preview"
        role="img"
        :aria-label="t('intake.screenshot.preview')"
        :width="bitmap.width"
        :height="bitmap.height"
        @pointerdown="onPointerDown"
        @pointermove="onPointerMove"
        @pointerup="onPointerUp"
      />
      <ul
        v-if="areas.length > 0"
        class="masker__areas"
        :aria-label="t('intake.screenshot.hiddenAreas')"
      >
        <li
          v-for="(area, index) in areas"
          :key="index"
        >
          {{ t('intake.screenshot.area', { number: index + 1, width: area.width, height: area.height }) }}
          <button
            type="button"
            :aria-label="t('intake.screenshot.removeArea', { number: index + 1 })"
            @click="removeArea(index)"
          >
            &times;
          </button>
        </li>
      </ul>
      <button
        type="button"
        @click="removeFile"
      >
        {{ t('intake.screenshot.remove') }}
      </button>
    </template>
    <p
      v-if="statusText"
      class="masker__status"
      :class="{ 'masker__status--error': unreadable }"
    >
      {{ statusText }}
    </p>
  </div>
</template>

<style scoped>
.masker { display: flex; flex-direction: column; align-items: flex-start; gap: var(--space-3); }
.masker__preview { max-width: 100%; height: auto; border: 1px solid var(--color-border-strong); border-radius: var(--radius-field); cursor: crosshair; touch-action: none; }
.masker__areas { margin: 0; padding-left: var(--space-5); }
.masker__status { margin: 0; color: var(--color-text-muted); }
.masker__status--error { color: var(--color-error); }
</style>
