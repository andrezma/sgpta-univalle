import { Navigate, Outlet } from 'react-router-dom'
import { useAuthStore, type Rol } from '@/store/authStore'

interface Props {
  roles?: Rol[]
  children?: React.ReactNode
}

export default function ProtectedRoute({ roles, children }: Props) {
  const { user, accessToken } = useAuthStore()

  if (!accessToken || !user) return <Navigate to="/login" replace />
  if (roles && !roles.includes(user.rol)) return <Navigate to="/dashboard" replace />

  return children ? <>{children}</> : <Outlet />
}
