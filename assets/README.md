# Assets

`agenda-template.html` is the deterministic A4 fallback used by `scripts/build_agenda.py`.

The bundled 头马识途 globe is the default. To use a different authorized image or a QR code, set the local file paths in the meeting JSON.

```json
{
  "logo_image": "assets/current-authorized-logo.png",
  "contact": {
    "label": "Contact VPM to join us!",
    "qr_image": "assets/current-real-qr.png"
  }
}
```

The builder resolves explicit paths relative to the meeting JSON and embeds the images in the HTML. An empty `logo_image` selects a text-only header. QR codes are optional.
