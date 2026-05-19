import { createTheme, alpha } from '@mui/material/styles';

// ── Tokens de marca — Universidad del Valle ──────────────────────────────────
export const brand = {
  main:    '#95042d',  // contraste blanco: 9.00:1 AAA
  light:   '#c4627a',  // contraste blanco: 3.91:1 — solo texto grande / íconos
  dark:    '#6b0020',  // contraste blanco: 12.76:1 AAA — hover / pressed
  web:     '#b5003a',  // contraste blanco: 6.94:1 AA — links
  pale:    '#fdf0f3',  // SOLO fondo — nunca como color de texto
} as const;

// ── Tipografía ────────────────────────────────────────────────────────────────
// Roboto distingue I, l y 1 visualmente — requerimiento de legibilidad
const fontFamily = [
  '"Roboto"',
  '"Segoe UI"',
  'system-ui',
  '-apple-system',
  'sans-serif',
].join(',');

const fontFamilyMono = [
  '"Roboto Mono"',
  '"Courier New"',
  'monospace',
].join(',');

// ── Tema principal ────────────────────────────────────────────────────────────
const theme = createTheme({
  palette: {
    primary: {
      main:          brand.main,
      light:         brand.light,
      dark:          brand.dark,
      contrastText:  '#ffffff',
    },
    secondary: {
      main:         '#455a64',   // Blue Grey 600 — acciones secundarias
      light:        '#718792',
      dark:         '#1c313a',
      contrastText: '#ffffff',
    },
    success: {
      main:         '#2e7d32',   // contratos activos, estado OK
      contrastText: '#ffffff',
    },
    warning: {
      main:         '#e65100',   // alerta vencimiento 60 días
      contrastText: '#ffffff',
    },
    error: {
      main:         '#c62828',   // alerta vencimiento 30 días, errores
      contrastText: '#ffffff',
    },
    info: {
      main:         '#01579b',   // información, tooltips
      contrastText: '#ffffff',
    },
    background: {
      default: '#f5f5f5',        // fondo de página
      paper:   '#ffffff',        // fondo de cards y formularios
    },
    text: {
      primary:   '#1a1a1a',
      secondary: '#555555',
      disabled:  '#9e9e9e',
    },
    // Tokens de marca disponibles como colores personalizados
    // Acceso: theme.palette.brand.pale, etc.
  },

  typography: {
    fontFamily,
    h1: { fontWeight: 700, fontSize: '2.5rem',   lineHeight: 1.2 },
    h2: { fontWeight: 600, fontSize: '2rem',     lineHeight: 1.3 },
    h3: { fontWeight: 600, fontSize: '1.5rem',   lineHeight: 1.4 },
    h4: { fontWeight: 500, fontSize: '1.25rem',  lineHeight: 1.4 },
    h5: { fontWeight: 500, fontSize: '1.125rem', lineHeight: 1.5 },
    h6: { fontWeight: 500, fontSize: '1rem',     lineHeight: 1.5 },
    body1:    { fontSize: '1rem',      lineHeight: 1.6 },
    body2:    { fontSize: '0.875rem',  lineHeight: 1.6 },
    caption:  { fontSize: '0.75rem',   lineHeight: 1.5 },
    overline: { fontSize: '0.75rem',   letterSpacing: '0.1em', textTransform: 'uppercase' },
    button:   { fontWeight: 500,       letterSpacing: '0.02em' },
  },

  shape: {
    borderRadius: 8,
  },

  spacing: 8,  // base: 8px → spacing(2) = 16px

  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          textTransform: 'none',  // evitar MAYÚSCULAS en botones
          fontWeight: 500,
          borderRadius: 8,
        },
        containedPrimary: {
          '&:hover': { backgroundColor: brand.dark },
        },
      },
      defaultProps: {
        disableElevation: true,
      },
    },

    MuiChip: {
      styleOverrides: {
        root: { borderRadius: 6 },
        colorPrimary: {
          // usar pale como fondo en chips informativos
          '&.MuiChip-outlined': {
            borderColor: brand.main,
            color: brand.main,
          },
        },
      },
    },

    MuiAppBar: {
      styleOverrides: {
        root: {
          backgroundColor: brand.main,
          color: '#ffffff',
        },
      },
      defaultProps: {
        elevation: 0,
      },
    },

    MuiDrawer: {
      styleOverrides: {
        paper: {
          borderRight: 'none',
          boxShadow: '2px 0 8px rgba(0,0,0,0.08)',
        },
      },
    },

    MuiCard: {
      defaultProps: { elevation: 0 },
      styleOverrides: {
        root: {
          border: '1px solid #e0e0e0',
          borderRadius: 12,
        },
      },
    },

    MuiTableHead: {
      styleOverrides: {
        root: {
          '& .MuiTableCell-head': {
            backgroundColor: brand.pale,
            color: brand.dark,
            fontWeight: 600,
          },
        },
      },
    },

    MuiAlert: {
      styleOverrides: {
        standardWarning: { backgroundColor: alpha('#e65100', 0.08) },
        standardError:   { backgroundColor: alpha('#c62828', 0.08) },
      },
    },

    MuiLink: {
      defaultProps: { underline: 'hover' },
      styleOverrides: {
        root: { color: brand.web },
      },
    },

    MuiTooltip: {
      defaultProps: { arrow: true },
    },

    MuiTextField: {
      defaultProps: { size: 'small', variant: 'outlined' },
    },

    MuiDataGrid: {
      styleOverrides: {
        root: {
          border: '1px solid #e0e0e0',
          borderRadius: 12,
          '& .MuiDataGrid-columnHeaders': {
            backgroundColor: brand.pale,
            color: brand.dark,
            fontWeight: 600,
          },
        },
      },
    },
  },
});

// ── Variante para código / IDs (MP-XX-YY-ZZ, NITs) ───────────────────────────
export const codeStyle = {
  fontFamily: fontFamilyMono,
  fontSize:   '0.875rem',
  backgroundColor: '#f5f5f5',
  padding:    '2px 6px',
  borderRadius: 4,
  color:      '#1a1a1a',
} as const;

export default theme;
