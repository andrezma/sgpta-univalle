import { useAuthStore, type Rol } from '@/store/authStore'

const WRITE_ROLES: Rol[] = ['ADMINISTRADOR', 'ANALISTA', 'DIRECTOR_TI']
const ADMIN_ROLES: Rol[] = ['ADMINISTRADOR']
const TI_ROLES: Rol[] = ['ADMINISTRADOR', 'DIRECTOR_TI']

export function usePermissions() {
  const rol = useAuthStore((s) => s.user?.rol)

  return {
    canWrite: rol ? WRITE_ROLES.includes(rol) : false,
    canAdmin: rol ? ADMIN_ROLES.includes(rol) : false,
    canManageTI: rol ? TI_ROLES.includes(rol) : false,
    hasRole: (roles: Rol[]) => (rol ? roles.includes(rol) : false),
    rol,
  }
}
