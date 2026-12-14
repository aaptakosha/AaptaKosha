// Android 15+ (API 35) makes TextView break lines on glyph bounds by default, while
// React Native measures Text on glyph advances. For Hindi/Sanskrit (Devanagari) the
// two disagree: the drawn text wraps to one more line than was measured, so vowel
// signs at the top get clipped (ि looks like ा) and the last line disappears.
// Setting useBoundsForWidth=false on the app's default TextView style makes drawing
// match measurement again. Upstream fix: react-native PR #58280.
// Config plugins are loaded by Expo as CommonJS.
// eslint-disable-next-line @typescript-eslint/no-require-imports
const { withAndroidStyles } = require("expo/config-plugins");

module.exports = function withTextBoundsFix(config) {
  return withAndroidStyles(config, (cfg) => {
    const styles = cfg.modResults;
    styles.resources.style = styles.resources.style || [];
    const list = styles.resources.style;
    const name = "AaptaKoshaTextView";
    if (!list.find((s) => s.$.name === name)) {
      list.push({ $: { name, parent: "android:Widget.TextView" }, item: [{ $: { name: "android:useBoundsForWidth", "tools:targetApi": "35" }, _: "false" }] });
    }
    const app = list.find((s) => s.$.name === "AppTheme");
    if (app) {
      app.item = (app.item || []).filter((i) => i.$.name !== "android:textViewStyle");
      app.item.push({ $: { name: "android:textViewStyle" }, _: `@style/${name}` });
    }
    styles.resources.$ = { ...(styles.resources.$ || {}), "xmlns:tools": "http://schemas.android.com/tools" };
    return cfg;
  });
};
