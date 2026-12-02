import { getCurrentScope, onScopeDispose, ref, type Ref } from 'vue'

/** Follow navigator.onLine and the window's online and offline events, for the Offline state of the work screens. */
export function useOnline(): Ref<boolean> {
  const online = ref<boolean>(typeof navigator === 'undefined' ? true : navigator.onLine)
  const goOnline = (): void => {
    online.value = true
  }
  const goOffline = (): void => {
    online.value = false
  }
  if (typeof window !== 'undefined') {
    window.addEventListener('online', goOnline)
    window.addEventListener('offline', goOffline)
    if (getCurrentScope()) {
      onScopeDispose(() => {
        window.removeEventListener('online', goOnline)
        window.removeEventListener('offline', goOffline)
      })
    }
  }
  return online
}
