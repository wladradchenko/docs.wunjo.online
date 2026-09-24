// Tokens copied from wunjo.online/website/tailwind.config.js so the docs match the site.
module.exports = {
  content: ["./_theme/wunjo/**/*.html"],
  theme: {
    extend: {
      colors: {
        offBlack: "#0c0c0c",
        offWhiteAlt: "#f6f6f6",
        darkText: "#404040",
        darkGray: "#7c7c7c",
        darkGrayAlt: "#666e7a",
        mediumGray: "#d0d4d4",
        lightGray: "#e4e5e6",
        footerGray: "#999999",
        customRed: "#fa433f",
        accent: "#12aa61",
      },
      fontFamily: {
        sans: ["Inter", "Helvetica Neue", "Arial", "sans-serif"],
        display: ["Inter Tight", "Inter", "Helvetica Neue", "Arial", "sans-serif"],
      },
    },
  },
};
