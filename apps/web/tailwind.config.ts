import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        ink: {
          950: "#0B1F2A",
          900: "#123040",
          800: "#1A4054",
          700: "#24556E",
        },
        sea: {
          600: "#0F766E",
          500: "#0D9488",
          100: "#CCFBF1",
        },
        sand: {
          50: "#F4F7F8",
          100: "#E8EEF1",
        },
        danger: "#B42318",
        warn: "#B54708",
      },
      fontFamily: {
        sans: ["var(--font-source)", "Segoe UI", "sans-serif"],
        display: ["var(--font-manrope)", "Segoe UI", "sans-serif"],
      },
      boxShadow: {
        soft: "0 1px 2px rgba(11,31,42,0.06), 0 8px 24px rgba(11,31,42,0.06)",
      },
    },
  },
  plugins: [],
};

export default config;
