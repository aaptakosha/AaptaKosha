// Adds Firebase (FCM, for push notifications) to app.json at build time.
// google-services.json is not committed (see .gitignore). EAS builds get it from the
// file env var GOOGLE_SERVICES_JSON; a local copy at apps/mobile/google-services.json works too.
// Without either, the app still builds; it just cannot receive remote pushes.
const fs = require("fs");
const path = require("path");

module.exports = ({ config }) => {
  const local = path.join(__dirname, "google-services.json");
  const file = process.env.GOOGLE_SERVICES_JSON || (fs.existsSync(local) ? "./google-services.json" : undefined);
  return file ? { ...config, android: { ...config.android, googleServicesFile: file } } : config;
};
