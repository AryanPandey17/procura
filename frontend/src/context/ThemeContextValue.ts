import { createContext } from "react";

export type ThemeMode = "light" | "dark";

export type ThemeState = {
  theme: ThemeMode;
  toggleTheme: () => void;
};

export const ThemeContext = createContext<ThemeState | null>(null);
