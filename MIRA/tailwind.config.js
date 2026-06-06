/** @type {import('tailwindcss').Config} */
export default {
  important: '.ac-root',
  prefix: 'ac-',
  corePlugins: {
    preflight: false
  },
  content: [
    './index.html',
    './src/views/Admin/**/*.vue',
    './src/components/Admin/**/*.vue'
  ],
  theme: {
    extend: {
      colors: {
        surface: '#f7f9fb',
        'on-surface': '#191c1e',
        'on-surface-variant': '#3f4945',
        primary: '#00342b',
        'primary-container': '#004d40',
        'surface-container-low': '#f2f4f6',
        'surface-container-lowest': '#ffffff',
        'surface-container-high': '#e6e8ea',
        'secondary-container': '#cce5dc',
        'on-secondary-container': '#506760',
        'primary-fixed': '#afefdd',
        'outline-variant': '#bfc9c4',
        tertiary: '#4e2013',
        'inverse-primary': '#94d3c1'
      },
      fontFamily: {
        inter: ['Inter', 'system-ui', 'sans-serif']
      },
      borderRadius: {
        DEFAULT: '0.125rem',
        lg: '0.25rem',
        xl: '0.5rem',
        full: '0.75rem'
      },
      boxShadow: {
        ambient: '0 24px 40px rgba(25, 28, 30, 0.05)'
      }
    }
  },
  plugins: []
}
