// Expo's default Metro config detects the pnpm workspace (watchFolders, nodeModulesPaths)
// automatically, so the shared TypeScript packages resolve from source.
const { getDefaultConfig } = require("expo/metro-config");

module.exports = getDefaultConfig(__dirname);
