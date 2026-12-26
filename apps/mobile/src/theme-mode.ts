/** Which theme the app is in, and the token set that goes with it. */
import { useColorScheme } from "react-native";
import { colors, darkColors, palette, paletteDark, type ThemeColors } from "./theme";

export type ThemeMode = "light" | "dark";

export function useTheme(): { mode: ThemeMode; colors: ThemeColors; palette: typeof palette } {
  const scheme = useColorScheme();
  const mode: ThemeMode = scheme === "dark" ? "dark" : "light";
  return {
    mode,
    colors: mode === "dark" ? darkColors : colors,
    palette: mode === "dark" ? (paletteDark as unknown as typeof palette) : palette,
  };
}
