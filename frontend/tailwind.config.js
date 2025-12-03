export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#333333",
        dark: {
          bg: "#000000",
          card: "#0D1117",
          text: "#FFFFFF",
        },
        light: {
          bg: "#F8F8F8",
          card: "#FFFFFF",
          text: "#333333",
        },
        success: "#6B8E6B",
        warning: "#C9A756",
        error: "#C47070",
        info: "#6B8FA3",
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
      }
    },
  },
  darkMode: 'class',
  plugins: [],
}
