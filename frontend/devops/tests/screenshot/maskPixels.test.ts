import { describe, expect, it } from 'vitest'

import { maskPixels } from '../../src/screenshot/maskPixels'
import type { MaskArea } from '../../src/screenshot/maskPixels'

const BLACK = [0, 0, 0, 255]
const ORIGINAL = [200, 100, 50, 255]

function anImage(width: number, height: number): Uint8ClampedArray {
  const pixels = new Uint8ClampedArray(width * height * 4)
  for (let i = 0; i < width * height; i += 1) {
    pixels.set(ORIGINAL, i * 4)
  }
  return pixels
}

function pixelAt(pixels: Uint8ClampedArray, width: number, x: number, y: number): number[] {
  const start = (y * width + x) * 4
  return Array.from(pixels.slice(start, start + 4))
}

function blackCount(pixels: Uint8ClampedArray): number {
  let count = 0
  for (let i = 0; i < pixels.length; i += 4) {
    if (Array.from(pixels.slice(i, i + 4)).join() === BLACK.join()) {
      count += 1
    }
  }
  return count
}

describe('maskPixels', () => {
  it('turns every pixel inside an area opaque black', () => {
    const result = maskPixels(anImage(4, 4), 4, 4, [{ x: 1, y: 1, width: 2, height: 2 }])
    for (const [x, y] of [
      [1, 1],
      [2, 1],
      [1, 2],
      [2, 2],
    ]) {
      expect(pixelAt(result, 4, x, y)).toEqual(BLACK)
    }
    expect(blackCount(result)).toBe(4)
  })

  it('leaves the pixels outside every area as they were', () => {
    const result = maskPixels(anImage(4, 4), 4, 4, [{ x: 1, y: 1, width: 2, height: 2 }])
    for (const [x, y] of [
      [0, 0],
      [3, 3],
      [0, 1],
      [3, 2],
      [1, 0],
      [2, 3],
    ]) {
      expect(pixelAt(result, 4, x, y)).toEqual(ORIGINAL)
    }
  })

  it('returns a new array of the same length', () => {
    const input = anImage(3, 2)
    const result = maskPixels(input, 3, 2, [{ x: 0, y: 0, width: 1, height: 1 }])
    expect(result).not.toBe(input)
    expect(result).toHaveLength(input.length)
  })

  it('never changes the input array', () => {
    const input = anImage(3, 3)
    const copy = input.slice()
    maskPixels(input, 3, 3, [{ x: 0, y: 0, width: 3, height: 3 }])
    expect(input).toEqual(copy)
  })

  it('returns an equal copy when there is no area', () => {
    const input = anImage(2, 2)
    const result = maskPixels(input, 2, 2, [])
    expect(result).toEqual(input)
    expect(result).not.toBe(input)
  })

  it.each<[string, MaskArea, number]>([
    ['past the right edge', { x: 2, y: 0, width: 10, height: 1 }, 2],
    ['past the bottom edge', { x: 0, y: 2, width: 1, height: 10 }, 2],
    ['before the left edge', { x: -2, y: 0, width: 3, height: 1 }, 1],
    ['above the top edge', { x: 0, y: -2, width: 1, height: 3 }, 1],
    ['around the whole image', { x: -5, y: -5, width: 20, height: 20 }, 16],
  ])('clamps an area that goes %s to the image', (_name, area, expected) => {
    const result = maskPixels(anImage(4, 4), 4, 4, [area])
    expect(result).toHaveLength(4 * 4 * 4)
    expect(blackCount(result)).toBe(expected)
  })

  it.each<[string, MaskArea]>([
    ['right of the image', { x: 4, y: 0, width: 2, height: 2 }],
    ['below the image', { x: 0, y: 4, width: 2, height: 2 }],
    ['left of the image', { x: -3, y: 0, width: 2, height: 2 }],
    ['above the image', { x: 0, y: -3, width: 2, height: 2 }],
    ['empty by width', { x: 1, y: 1, width: 0, height: 2 }],
    ['empty by height', { x: 1, y: 1, width: 2, height: 0 }],
  ])('changes nothing for an area %s', (_name, area) => {
    const input = anImage(4, 4)
    expect(maskPixels(input, 4, 4, [area])).toEqual(input)
  })

  it('masks overlapping areas as one region', () => {
    const result = maskPixels(anImage(4, 4), 4, 4, [
      { x: 0, y: 0, width: 2, height: 2 },
      { x: 1, y: 1, width: 2, height: 2 },
    ])
    expect(blackCount(result)).toBe(7)
    expect(pixelAt(result, 4, 1, 1)).toEqual(BLACK)
    expect(pixelAt(result, 4, 2, 2)).toEqual(BLACK)
    expect(pixelAt(result, 4, 3, 3)).toEqual(ORIGINAL)
    expect(pixelAt(result, 4, 2, 0)).toEqual(ORIGINAL)
  })

  it('masks areas that do not touch each other', () => {
    const result = maskPixels(anImage(5, 1), 5, 1, [
      { x: 0, y: 0, width: 1, height: 1 },
      { x: 4, y: 0, width: 1, height: 1 },
    ])
    expect(pixelAt(result, 5, 0, 0)).toEqual(BLACK)
    expect(pixelAt(result, 5, 2, 0)).toEqual(ORIGINAL)
    expect(pixelAt(result, 5, 4, 0)).toEqual(BLACK)
  })

  it('makes a semi-transparent pixel opaque black', () => {
    const input = new Uint8ClampedArray([10, 20, 30, 40])
    const result = maskPixels(input, 1, 1, [{ x: 0, y: 0, width: 1, height: 1 }])
    expect(Array.from(result)).toEqual(BLACK)
  })

  it.each([
    ['too short', 15],
    ['too long', 17],
    ['empty', 0],
  ])('throws a RangeError when the length is %s for the size', (_name, length) => {
    expect(() => maskPixels(new Uint8ClampedArray(length), 2, 2, [])).toThrow(RangeError)
  })

  it('accepts an array of exactly width times height times four', () => {
    expect(() => maskPixels(new Uint8ClampedArray(2 * 3 * 4), 2, 3, [])).not.toThrow()
  })
})
