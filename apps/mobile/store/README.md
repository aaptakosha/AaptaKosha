# Google Play store graphics

| File | Use | Notes |
|---|---|---|
| app-icon-512.png | Play app icon (512x512, 32-bit PNG) | `assets/icon.png` downscaled, so the store icon matches the launcher icon |
| feature-graphic-1024x500.png | Feature graphic | Kosha mark + name + tagline, content centred |
| phone-01-home.png | Screenshot 1 | Home: greeting, streak/goal, Daily Quiz + Practice, shloka of the day |
| phone-02-explore.png | Screenshot 2 | Home scrolled to the Explore grid |
| phone-03-samhita-library.png | Screenshot 3 | Samhita tab: the five Samhitas with their colours |
| phone-04-chapter-reader.png | Screenshot 4 | Charaka Sutrasthana 1 reader: shloka, Hindi translation, explanation |
| phone-05-bams-syllabus.png | Screenshot 5 | BAMS 1st Year subjects and papers |
| phone-06-daily-quiz.png | Screenshot 6 | Daily Quiz question answered, with source verse |

Screenshots are the real Expo app rendered through react-native-web (`expo export --platform web`)
in headless Chromium at 412x732 CSS px, DPR 2.62 (1080x1920), fresh install with no account, so the
streak and goal show their real empty values (0, 0/3). A caption band in brand colours sits on top.
Web-only render workaround used for the capture (not committed): Pressable style functions under
`<Link asChild>` were resolved to their resting state, which is what Android shows.
