import json

config = {
    "colors": {
        "surface-container-lowest": "#0d0e17",
        "secondary-fixed": "#ffd7f0",
        "inverse-primary": "#006970",
        "surface-container-low": "#1a1b24",
        "on-error": "#690005",
        "tertiary": "#faf3ff",
        "primary-fixed-dim": "#00dbe9",
        "on-tertiary": "#3c0090",
        "secondary": "#fface8",
        "surface-tint": "#00dbe9",
        "surface-container-highest": "#33343e",
        "on-surface-variant": "#b9cacb",
        "secondary-container": "#ff24e4",
        "outline": "#849495",
        "primary-fixed": "#7df4ff",
        "tertiary-container": "#e1d2ff",
        "secondary-fixed-dim": "#fface8",
        "background": "#12131c",
        "on-secondary": "#5e0053",
        "primary-container": "#00f0ff",
        "on-error-container": "#ffdad6",
        "on-primary-container": "#006970",
        "on-background": "#e3e1ef",
        "surface-container-high": "#282933",
        "on-tertiary-fixed-variant": "#5700c9",
        "on-secondary-fixed-variant": "#840076",
        "on-surface": "#e3e1ef",
        "surface": "#12131c",
        "surface-variant": "#33343e",
        "on-secondary-fixed": "#3a0033",
        "tertiary-fixed": "#e9ddff",
        "on-primary-fixed": "#002022",
        "on-tertiary-container": "#7213ff",
        "on-primary": "#00363a",
        "inverse-surface": "#e3e1ef",
        "on-primary-fixed-variant": "#004f54",
        "surface-dim": "#12131c",
        "error-container": "#93000a",
        "on-secondary-container": "#520049",
        "inverse-on-surface": "#2f303a",
        "surface-bright": "#383843",
        "surface-container": "#1e1f29",
        "on-tertiary-fixed": "#23005b",
        "primary": "#dbfcff",
        "tertiary-fixed-dim": "#d1bcff",
        "outline-variant": "#3b494b",
        "error": "#ffb4ab"
    },
    "borderRadius": {
        "DEFAULT": "0.125rem",
        "lg": "0.25rem",
        "xl": "0.5rem",
        "full": "0.75rem"
    },
    "spacing": {
        "margin-mobile": "20px",
        "container-max": "1440px",
        "margin-desktop": "64px",
        "gutter": "24px",
        "unit": "4px"
    },
    "fontFamily": {
        "label-caps": ["JetBrains Mono"],
        "headline-md": ["Sora"],
        "display-lg-mobile": ["Sora"],
        "display-lg": ["Sora"],
        "body-lg": ["Inter"],
        "body-md": ["Inter"]
    },
    "fontSize": {
        "label-caps": ["12px", {"lineHeight": "1", "letterSpacing": "0.15em", "fontWeight": "500"}],
        "headline-md": ["24px", {"lineHeight": "1.3", "letterSpacing": "0.03em", "fontWeight": "600"}],
        "display-lg-mobile": ["32px", {"lineHeight": "1.2", "letterSpacing": "0.02em", "fontWeight": "700"}],
        "display-lg": ["48px", {"lineHeight": "1.1", "letterSpacing": "0.05em", "fontWeight": "700"}],
        "body-lg": ["18px", {"lineHeight": "1.6", "letterSpacing": "0", "fontWeight": "400"}],
        "body-md": ["16px", {"lineHeight": "1.6", "letterSpacing": "0", "fontWeight": "400"}]
    }
}

css = "@import \"tailwindcss\";\n\n@theme {\n"

for k, v in config["colors"].items():
    css += f"  --color-{k}: {v};\n"

for k, v in config["borderRadius"].items():
    name = f"--radius-{k}" if k != "DEFAULT" else "--radius"
    css += f"  {name}: {v};\n"

for k, v in config["spacing"].items():
    css += f"  --spacing-{k}: {v};\n"

for k, v in config["fontFamily"].items():
    css += f"  --font-{k}: '{v[0]}';\n"

for k, v in config["fontSize"].items():
    css += f"  --text-{k}: {v[0]};\n"
    css += f"  --text-{k}--line-height: {v[1]['lineHeight']};\n"
    css += f"  --text-{k}--letter-spacing: {v[1]['letterSpacing']};\n"
    css += f"  --text-{k}--font-weight: {v[1]['fontWeight']};\n"

css += "}\n"

with open("frontend/app/globals.css", "w") as f:
    f.write(css)
