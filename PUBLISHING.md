# Publish and present the interactive lecture

## Netlify

The repository root is already configured as the Netlify publish directory. `netlify.toml` rewrites `/` to `BC-Complete.html`, so the deck opens at the site root.

Two simple deployment options:

1. Connect this folder's Git repository in Netlify and deploy with no build command.
2. In Netlify Drop, upload the entire folder so `BC-Complete.html`, `assets/`, and `netlify.toml` stay together.

Do not upload the HTML alone: several legacy slides use files under `assets/pdf-pages/`.

## Presentation controls

- Left / right arrows, Page Up / Page Down, or Space: navigate.
- `F`: browser fullscreen.
- `P`: high-quality projector mode. This replaces fractional GPU transform scaling with layout zoom and disables blur transitions.
- `Q`: open the audience-question menu. On a question slide, `Q` opens that slide's case directly.
- In a question: ask the audience to vote A/B/C, click the consensus choice, then press `V` to reveal the answer and evidence.
- `S`: copy a shareable URL for the current slide.
- `R`: return to the first slide.
- A direct URL such as `https://your-site.netlify.app/#12` opens a specific teaching slide.
- Add `?projector=1` to force crisp mode on first load: `https://your-site.netlify.app/?projector=1#1`.

The built-in audience questions are presenter-led and work offline: audience members answer by raising hands or calling A/B/C. Real-time aggregation from individual phones requires a shared data service, such as Slido/Mentimeter or a Netlify Function connected to persistent storage. A purely static Netlify page cannot reliably share vote state between devices.

## Projector checklist

1. Set Windows display mode to **Duplicate** and choose the projector's native resolution.
2. Set browser zoom to 100% and press `F`, then `P`.
3. Avoid HDMI splitters or wireless casting paths that force 720p or chroma subsampling when text quality matters.
4. Keep the generated PDF as the offline fallback.

## PDF export

Open the deployed or local HTTP URL in Chromium, choose **Print**, then **Save as PDF** with margins set to none and background graphics enabled. The deck's print CSS creates one 16:9 page per slide, keeps the evidence bands on their teaching pages, and removes all interactive controls.
