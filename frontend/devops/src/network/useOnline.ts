import { getCurrentScope, onScopeDispose, readonly, ref, type Ref } from 'vue'

export interface OnlineState {
  online: Readonly<Ref<boolean>>
}

/** Follow navigator.onLine and the window's online and offline events (Offline state of S-F25-01 to S-F25-03 and of the work screens). */
export function useOnline(): OnlineState {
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
  return { online: readonly(online) }
}
