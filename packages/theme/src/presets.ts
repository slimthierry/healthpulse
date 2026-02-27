import type { BrandPalette, ThemeConfig } from './types';

export const brandPalette: BrandPalette = {
  50: '#EEF7F0',
  100: '#D5ECD9',
  200: '#ACDAB6',
  300: '#7AC48A',
  400: '#4FAE63',
  500: '#2D9F50',
  600: '#238740',
  700: '#1B6B32',
  800: '#145226',
  900: '#0E3C1C',
  950: '#092010',
};

export const defaultConfig: ThemeConfig = {
  storageKey: 'healthpulse-theme',
  defaultMode: 'system',
  brand: brandPalette,
};
