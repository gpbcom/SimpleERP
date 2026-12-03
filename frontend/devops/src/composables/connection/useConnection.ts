import { getCurrentScope, onScopeDispose, readonly, ref, type Ref } from 'vue'

export interface Connection {
  online: Readonly<Ref<boolean>>
}

/** Follow the browser's connection through navigator.onLine and the window's online and offline events (Offline states of S-F25-04 and S-F25-21). */
export function useConnection(): Connection {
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
