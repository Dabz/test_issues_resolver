# Test Issues Resolver

This repository demonstrates customizable font styles and sizes.

## Customizable Fonts

Users can now define their own font styles and sizes using the provided configuration system.

### Configuration

Edit `font-config.json` to customize fonts:

```json
{
  "fonts": {
    "body": {
      "family": "system-ui, -apple-system, sans-serif",
      "size": "16px",
      "weight": "400",
      "lineHeight": "1.5"
    },
    "heading": {
      "family": "system-ui, -apple-system, sans-serif",
      "size": "24px",
      "weight": "700",
      "lineHeight": "1.2"
    },
    "code": {
      "family": "monospace",
      "size": "14px",
      "weight": "400",
      "lineHeight": "1.6"
    }
  }
}
```

### Usage

Include the `fonts.css` file in your HTML:

```html
<link rel="stylesheet" href="fonts.css">
```

Or override CSS variables directly in your stylesheet:

```css
:root {
  --font-body-family: 'Arial', sans-serif;
  --font-body-size: 18px;
  --font-heading-family: 'Georgia', serif;
  --font-heading-size: 28px;
}
```

### Font Types

- **Body**: Default text font for paragraphs and general content
- **Heading**: Font for headings (h1-h6)
- **Code**: Monospace font for code blocks and inline code

### Properties

Each font type supports:
- `family`: Font family stack
- `size`: Font size (px, rem, em, etc.)
- `weight`: Font weight (100-900)
- `lineHeight`: Line height for readability
