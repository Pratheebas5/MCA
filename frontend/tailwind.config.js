/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    darkMode: 'class',
    theme: {
        extend: {
            colors: {
                mca: {
                    navy: '#1a237e', // Primary
                    blue: '#0d47a1', // Secondary
                    orange: '#ff6f00', // Accent (Saffron)
                    green: '#2e7d32', // Success
                    red: '#c62828', // Danger
                    warning: '#f57f17', // Warning
                    light: '#f5f5f5',
                    dark: '#263238', // Text
                }
            },
            fontFamily: {
                sans: ['Inter', 'sans-serif'],
                heading: ['Poppins', 'sans-serif'],
            }
        },
    },
    plugins: [
        require('@tailwindcss/forms'),
        require('@tailwindcss/typography'),
    ],
}
