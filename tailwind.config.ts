import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        cream: "#FDF7F1",
        cream2: "#FBF1E8",
        card: "#FFFFFF",
        ink: "#4A3B32",
        ink2: "#8A7767",
        ink3: "#B7A797",
        line: "#F1E6DB",
        line2: "#E7D8C9",
        peach: "#E4885F",
        peachL: "#F6C9AE",
        peachS: "#FCEFE6",
        lilac: "#9E8FC9",
        lilacS: "#F0ECFA",
        sage: "#87A991",
        sageS: "#E9F1EB",
        butter: "#DDB35C",
        butterS: "#FBF2DE",
        rose: "#DC9AA3",
        roseS: "#FAEBEC",
        brown: "#A9805F",
        clay: "#C8735F",
      },
      borderRadius: {
        card: "20px",
        cardsm: "16px",
      },
      fontFamily: {
        sans: [
          "PingFang SC",
          "Hiragino Sans GB",
          "Microsoft YaHei",
          "Noto Sans SC",
          "sans-serif",
        ],
      },
    },
  },
  plugins: [],
};

export default config;
