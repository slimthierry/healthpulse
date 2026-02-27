import type { Config } from 'tailwindcss';

export default {
  darkMode: 'class',
  content: [
    './index.html',
    './src/**/*.{ts,tsx}',
    '../../packages/ui/src/**/*.{ts,tsx}',
    '../../packages/theme/src/**/*.{ts,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#EEF7F0',
          100: '#D5EDDA',
          200: '#A8DAB5',
          300: '#7BC88F',
          400: '#4DB56A',
          500: '#2D9F50',
          600: '#248040',
          700: '#1B6030',
          800: '#124020',
          900: '#092010',
        },
        surface: {
          primary: 'rgb(var(--theme-bg-primary) / <alpha-value>)',
          secondary: 'rgb(var(--theme-bg-secondary) / <alpha-value>)',
          tertiary: 'rgb(var(--theme-bg-tertiary) / <alpha-value>)',
        },
        content: {
          primary: 'rgb(var(--theme-text-primary) / <alpha-value>)',
          secondary: 'rgb(var(--theme-text-secondary) / <alpha-value>)',
          tertiary: 'rgb(var(--theme-text-tertiary) / <alpha-value>)',
          inverted: 'rgb(var(--theme-text-inverted) / <alpha-value>)',
        },
        edge: {
          primary: 'rgb(var(--theme-border-primary) / <alpha-value>)',
          secondary: 'rgb(var(--theme-border-secondary) / <alpha-value>)',
        },
      },
    },
  },
  plugins: [],
} satisfies Config;
