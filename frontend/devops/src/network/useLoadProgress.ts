import { getCurrentScope, onScopeDispose, readonly, ref, type Ref } from 'vue'

export interface LoadProgress {
  slow: Readonly<Ref<boolean>>
  start: () => void
  stop: () => void
}

/** Turn `slow` true once a load lasts past the threshold, for the progress line of the Loading states. */
export function useLoadProgress(thresholdMs = 1000): LoadProgress {
  const slow = ref(false)
  let timer: ReturnType<typeof setTimeout> | undefined

  function clear(): void {
    if (timer !== undefined) {
      clearTimeout(timer)
      timer = undefined
    }
  }

  function start(): void {
    clear()
    slow.value = false
    timer = setTimeout(() => {
      timer = undefined
      slow.value = true
    }, thresholdMs)
  }

  function stop(): void {
    clear()
    slow.value = false
  }

  if (getCurrentScope()) {
    onScopeDispose(clear)
  }
  return { slow: readonly(slow), start, stop }
}
