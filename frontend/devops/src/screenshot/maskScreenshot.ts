import { maskPixels } from './maskPixels'
import type { MaskArea } from './maskPixels'

/**
 * Mask areas of a screenshot and re-encode it as PNG.
 * Re-encoding drops every metadata block of the original, which is never sent.
 */
export async function maskScreenshot(image: Blob, areas: MaskArea[]): Promise<Blob> {
  const bitmap = await createImageBitmap(image)
  try {
    const canvas = document.createElement('canvas')
    canvas.width = bitmap.width
    canvas.height = bitmap.height
    const context = canvas.getContext('2d')
    if (context === null) {
      throw new Error('The canvas has no 2D context.')
    }
    context.drawImage(bitmap, 0, 0)
    const source = context.getImageData(0, 0, canvas.width, canvas.height)
    const masked = maskPixels(source.data, canvas.width, canvas.height, areas)
    context.putImageData(new ImageData(masked, canvas.width, canvas.height), 0, 0)
    return await new Promise<Blob>((resolve, reject) => {
      canvas.toBlob((blob) => {
        if (blob === null) {
          reject(new Error('The masked screenshot could not be encoded.'))
        } else {
          resolve(blob)
        }
      }, 'image/png')
    })
  } finally {
    bitmap.close()
  }
}
