export interface MaskArea {
  x: number
  y: number
  width: number
  height: number
}

const CHANNELS = 4
const OPAQUE = 255

/**
 * Return a copy of RGBA pixels with each area turned opaque black.
 * Areas are clamped to the image. The input is never changed.
 */
export function maskPixels(
  pixels: Uint8ClampedArray,
  width: number,
  height: number,
  areas: MaskArea[],
): Uint8ClampedArray<ArrayBuffer> {
  if (pixels.length !== width * height * CHANNELS) {
    throw new RangeError(
      `Expected ${width * height * CHANNELS} values for a ${width}x${height} image, got ${pixels.length}.`,
    )
  }
  const result = pixels.slice()
  for (const area of areas) {
    const left = Math.max(0, area.x)
    const top = Math.max(0, area.y)
    const right = Math.min(width, area.x + area.width)
    const bottom = Math.min(height, area.y + area.height)
    for (let y = top; y < bottom; y += 1) {
      for (let x = left; x < right; x += 1) {
        const start = (y * width + x) * CHANNELS
        result[start] = 0
        result[start + 1] = 0
        result[start + 2] = 0
        result[start + 3] = OPAQUE
      }
    }
  }
  return result
}
