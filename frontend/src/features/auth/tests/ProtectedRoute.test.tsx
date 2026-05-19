import { describe, it, expect, beforeEach } from 'vitest'
import { screen } from '@testing-library/react'
import { render } from '@/test/utils'
import ProtectedRoute from '../ProtectedRoute'
import { useAuthStore } from '@/store/authStore'

const mockUser = {
  id: 'uuid-123',
  username: 'jramirez',
  email: 'jramirez@correounivalle.edu.co',
  rol: 'ANALISTA' as const,
}

beforeEach(() => {
  useAuthStore.setState({ user: null, accessToken: null, refreshToken: null })
})

describe('ProtectedRoute', () => {
  it('redirige a /login si no hay token', () => {
    render(<ProtectedRoute><div>Contenido</div></ProtectedRoute>, {
      initialEntries: ['/dashboard'],
    })
    expect(screen.queryByText('Contenido')).not.toBeInTheDocument()
  })

  it('muestra children si hay token y usuario', () => {
    useAuthStore.setState({ user: mockUser, accessToken: 'tok', refreshToken: 'ref' })

    render(<ProtectedRoute><div>Contenido protegido</div></ProtectedRoute>, {
      initialEntries: ['/dashboard'],
    })
    expect(screen.getByText('Contenido protegido')).toBeInTheDocument()
  })

  it('redirige si el rol no está permitido', () => {
    useAuthStore.setState({ user: mockUser, accessToken: 'tok', refreshToken: 'ref' })

    render(
      <ProtectedRoute roles={['ADMINISTRADOR']}>
        <div>Solo admin</div>
      </ProtectedRoute>,
      { initialEntries: ['/admin'] },
    )
    expect(screen.queryByText('Solo admin')).not.toBeInTheDocument()
  })

  it('muestra children si el rol está en la lista permitida', () => {
    useAuthStore.setState({ user: mockUser, accessToken: 'tok', refreshToken: 'ref' })

    render(
      <ProtectedRoute roles={['ANALISTA', 'ADMINISTRADOR']}>
        <div>Acceso analista</div>
      </ProtectedRoute>,
      { initialEntries: ['/sistemas'] },
    )
    expect(screen.getByText('Acceso analista')).toBeInTheDocument()
  })
})
