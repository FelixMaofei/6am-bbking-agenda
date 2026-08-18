# Assets

`agenda-template.html` is the deterministic A4 fallback used by `scripts/build_agenda.py`.

This public package intentionally includes no Toastmasters logo, member image, or QR code. For a current meeting, place an authorized logo and real QR beside the meeting JSON and reference them with:

```json
{
  "logo_image": "assets/current-authorized-logo.png",
  "contact": {
    "label": "Contact VPM to join us!",
    "qr_image": "assets/current-real-qr.png"
  }
}
```

Relative paths are resolved from the meeting JSON folder and embedded into the generated HTML. If no logo or QR is supplied, the template omits it cleanly. Never generate or redraw either asset.
