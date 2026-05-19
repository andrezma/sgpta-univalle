import { Routes, Route, Navigate } from 'react-router-dom'
import { lazy, Suspense } from 'react'
import { CircularProgress, Box } from '@mui/material'
import MainLayout from '@/layouts/MainLayout'
import AuthLayout from '@/layouts/AuthLayout'
import ProtectedRoute from '@/features/auth/ProtectedRoute'

const LoginPage = lazy(() => import('@/pages/auth/LoginPage'))
const DashboardPage = lazy(() => import('@/pages/dashboard/DashboardPage'))
const ProcessPage = lazy(() => import('@/pages/process/ProcessPage'))
const SystemsPage = lazy(() => import('@/pages/systems/SystemsPage'))
const SystemDetailPage = lazy(() => import('@/pages/systems/SystemDetailPage'))
const SystemFormPage = lazy(() => import('@/pages/systems/SystemFormPage'))
const PersonsPage = lazy(() => import('@/pages/persons/PersonsPage'))
const PersonDetailPage = lazy(() => import('@/pages/persons/PersonDetailPage'))
const VendorsPage = lazy(() => import('@/pages/vendors/VendorsPage'))
const VendorDetailPage = lazy(() => import('@/pages/vendors/VendorDetailPage'))
const GraphPage = lazy(() => import('@/pages/graph/GraphPage'))
const SearchPage = lazy(() => import('@/pages/search/SearchPage'))
const ReportsPage = lazy(() => import('@/pages/reports/ReportsPage'))
const ImportExportPage = lazy(() => import('@/pages/import-export/ImportExportPage'))
const UsersPage = lazy(() => import('@/pages/admin/UsersPage'))

function Loader() {
  return (
    <Box display="flex" justifyContent="center" alignItems="center" minHeight="60vh">
      <CircularProgress />
    </Box>
  )
}

export function AppRoutes() {
  return (
    <Suspense fallback={<Loader />}>
      <Routes>
        <Route element={<AuthLayout />}>
          <Route path="/login" element={<LoginPage />} />
        </Route>

        <Route element={<ProtectedRoute />}>
          <Route element={<MainLayout />}>
            <Route index element={<Navigate to="/dashboard" replace />} />
            <Route path="/dashboard" element={<DashboardPage />} />
            <Route path="/procesos/*" element={<ProcessPage />} />
            <Route path="/sistemas" element={<SystemsPage />} />
            <Route path="/sistemas/nuevo" element={<SystemFormPage />} />
            <Route path="/sistemas/:id" element={<SystemDetailPage />} />
            <Route path="/sistemas/:id/editar" element={<SystemFormPage />} />
            <Route path="/personas" element={<PersonsPage />} />
            <Route path="/personas/:id" element={<PersonDetailPage />} />
            <Route path="/proveedores" element={<VendorsPage />} />
            <Route path="/proveedores/:id" element={<VendorDetailPage />} />
            <Route path="/grafo" element={<GraphPage />} />
            <Route path="/busqueda" element={<SearchPage />} />
            <Route path="/reportes" element={<ReportsPage />} />
            <Route path="/importacion" element={<ImportExportPage />} />
            <Route
              path="/admin/usuarios"
              element={
                <ProtectedRoute roles={['ADMINISTRADOR']}>
                  <UsersPage />
                </ProtectedRoute>
              }
            />
          </Route>
        </Route>

        <Route path="*" element={<Navigate to="/dashboard" replace />} />
      </Routes>
    </Suspense>
  )
}
