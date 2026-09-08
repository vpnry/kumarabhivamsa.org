/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./*.html", "./*.js"],
  theme: {
      extend: {
          colors: {
              saffron: {
                  50: '#FFF9F0',
                  100: '#FFF0D6',
                  200: '#FFE0AD',
                  300: '#FFCB7D',
                  400: '#FFB047',
                  500: '#E8922A',
                  600: '#C9701A',
                  700: '#A85218',
                  800: '#8A4119',
                  900: '#733718',
              },
              temple: {
                  50: '#F7F3EE',
                  100: '#EDE5D8',
                  200: '#DCC9B0',
                  300: '#C6A479',
                  400: '#B48B56',
                  500: '#A67541',
                  600: '#8E5E35',
                  700: '#72482E',
                  800: '#5F3B2A',
                  900: '#513229',
              }
          }
      }
  },
  plugins: [],
}
