import { describe, it, expect, beforeEach } from 'vitest'
import { renderHook } from '@testing-library/react'
import { usePermissions } from '../usePermissions'
import { useAuthStore } from '@/store/authStore'

function setRol(rol: string) {
  useAuthStore.setState({
    user: { id: 'u1', username: 'x', email: 'x@x.co', rol: rol as any },
    accessToken: 'tok',
    refreshToken: 'ref',
  })
}

beforeEach(() => {
  useAuthStore.setState({ user: null, accessToken: null, refreshToken: null })
})

describe('usePermissions', () => {
  it('sin usuario no tiene permisos', () => {
    const { result } = renderHook(() => usePermissions())
    expect(result.current.canWrite).toBe(false)
    expect(result.current.canAdmin).toBe(false)
    expect(result.current.canManageTI).toBe(false)
  })

  it('CONSULTOR solo lectura', () => {
    setRol('CONSULTOR')
    const { result } = renderHook(() => usePermissions())
    expect(result.current.canWrite).toBe(false)
    expect(result.current.canAdmin).toBe(false)
  })

  it('ANALISTA puede escribir pero no administrar', () => {
    setRol('ANALISTA')
    const { result } = renderHook(() => usePermissions())
    expect(result.current.canWrite).toBe(true)
    expect(result.current.canAdmin).toBe(false)
    expect(result.current.canManageTI).toBe(false)
  })

  it('DIRECTOR_TI puede gestionar TI', () => {
    setRol('DIRECTOR_TI')
    const { result } = renderHook(() => usePermissions())
    expect(result.current.canWrite).toBe(true)
    expect(result.current.canManageTI).toBe(true)
    expect(result.current.canAdmin).toBe(false)
  })

  it('ADMINISTRADOR tiene todos los permisos', () => {
    setRol('ADMINISTRADOR')
    const { result } = renderHook(() => usePermissions())
    expect(result.current.canWrite).toBe(true)
    expect(result.current.canAdmin).toBe(true)
    expect(result.current.canManageTI).toBe(true)
  })

  it('hasRole verifica correctamente', () => {
    setRol('ANALISTA')
    const { result } = renderHook(() => usePermissions())
    expect(result.current.hasRole(['ANALISTA', 'ADMINISTRADOR'])).toBe(true)
    expect(result.current.hasRole(['ADMINISTRADOR'])).toBe(false)
  })
})
