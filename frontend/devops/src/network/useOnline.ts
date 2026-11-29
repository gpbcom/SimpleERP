import { getCurrentScope, onScopeDispose, readonly, ref, type Ref } from 'vue'

export interface OnlineState {
  online: Readonly<Ref<boolean>>
}

/** Follow the browser's online and offline events (Offline state of S-F25-01 to S-F25-03). */
export function useOnline(): OnlineState {
  const online = ref<boolean>(typeof navigator === 'undefined' ? true : navigator.onLine)
  const update = (): void => {
    online.value = navigator.onLine
  }
  if (typeof window !== 'undefined') {
    window.addEventListener('online', update)
    window.addEventListener('offline', update)
    if (getCurrentScope()) {
      onScopeDispose(() => {
        window.removeEventListener('online', update)
        window.removeEventListener('offline', update)
      })
    }
  }
  return { online: readonly(online) }
}
