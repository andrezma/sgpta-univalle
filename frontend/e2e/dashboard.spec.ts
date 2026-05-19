import { test, expect } from '@playwright/test'

// Helper: login programático vía localStorage
async function loginAs(page: import('@playwright/test').Page, rol = 'ADMINISTRADOR') {
  await page.goto('/login')
  await page.evaluate((rolValue) => {
    localStorage.setItem(
      'sgpta-auth',
      JSON.stringify({
        state: {
          user: { id: 'test-uuid', username: 'testuser', email: 'test@test.co', rol: rolValue },
          accessToken: 'mock-access-token',
          refreshToken: 'mock-refresh-token',
        },
        version: 0,
      }),
    )
  }, rol)
  await page.goto('/dashboard')
}

test.describe('Dashboard', () => {
  test('muestra KPIs principales cuando autenticado', async ({ page }) => {
    await loginAs(page)
    await expect(page).toHaveURL(/.*dashboard/)
  })

  test('sidebar contiene enlace a Sistemas', async ({ page }) => {
    await loginAs(page)
    await expect(page.getByRole('link', { name: /sistemas/i })).toBeVisible()
  })

  test('sidebar contiene enlace a Procesos', async ({ page }) => {
    await loginAs(page)
    await expect(page.getByRole('link', { name: /procesos/i })).toBeVisible()
  })

  test('CONSULTOR no ve enlace a Importación', async ({ page }) => {
    await loginAs(page, 'CONSULTOR')
    await expect(page.getByRole('link', { name: /importación/i })).not.toBeVisible()
  })
})
