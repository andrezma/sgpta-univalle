import '@testing-library/jest-dom'
import { afterEach, vi } from 'vitest'
import { cleanup } from '@testing-library/react'

afterEach(() => {
  cleanup()
})

// Mock import.meta.env
vi.stubGlobal('import.meta', {
  env: { VITE_API_URL: 'http://localhost:8000' },
})
