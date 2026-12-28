# Development Environment
VS Code with following plugins
* Hugofy
* Hugo Snippet

The site uses [Blowfish](https://blowfish.page/docs/installation/) v3.14.0 as a Git submodule. Use Hugo 0.173.0 (Extended on Linux), matching the GitHub Pages workflow. No Node dependencies are required.

```sh
git submodule update --init --recursive
hugo server
```

The default font is Paperozi (Paperlogy), loaded from the supplied jsDelivr URLs in `assets/css/custom.css`. Theme overrides live in `layouts/`; keep the submodule unmodified. `image` front matter works alongside Blowfish's `featureimage`, including page bundles, static images, and legacy shared uploads.

The site uses the `github` color scheme with the Blowfish documentation layout: a floating header, cards, fading background hero images, and the example site's animated wave SVG in `assets/images/site-background.svg`.

Legacy `![center](image)` images remain centered at half width; `figure align="center"` and figure captions retain their centered layout. Restart an existing Hugo preview after adding theme assets if it still renders an earlier cached layout.

Legacy `image_y: 20%` sets `object-position: center 20%` on thumbnails and article background images. Explicit Blowfish `imagePositionFeature` (thumbnail) or `imagePosition` (background) takes priority.

Article background images support `image_mode: wide` (the default) and `image_mode: fit`. `wide` fills the browser as before. `fit` uses the site's content container, including the table of contents and responsive gutters. Landscape and square images fill this area with cropping; `image_y` and `imagePosition` control the crop position. Portrait images shrink proportionally to fit completely inside the hero and align with the right edge of the content container. Portraits are not cropped, so position settings do not shift them. Fitted images keep a clear center and blend into the animated wave canvas along the left, right, and bottom edges using a subtle blurred layer and transparency gradients. The bottom fade starts at 60% of the image height. With `layoutBackgroundBlur` enabled and the default `fade` style, scroll blur starts after 150px and reaches at most 8px as the fitted image fades out. The theme's accessibility settings to disable blur or background images are respected. Thumbnails in lists keep their existing layout.

```yaml
image: feature.jpg
image_mode: fit
```

The header uses the existing favicon artwork as its logo. Callouts use Blowfish's native Markdown admonitions; emoji names such as `{icon=":books:"}` work alongside the built-in SVG icon names:

```md
> [!TIP] 도서 정보
> https://product.kyobobook.co.kr/detail/S000215710544
{icon=":books:"}
```

Keep the existing `baseurl`, languages, permalinks, front matter URLs/aliases, and pagination size when updating the theme. To verify a migration, build the previous theme into a separate directory before changing it, then compare with a clean new build:

```sh
# Before changing the theme:
hugo --destination /tmp/interp-stack-baseline

# After changing the theme:
hugo --minify --destination /tmp/interp-blowfish-build
python3 scripts/check-theme-migration.py /tmp/interp-stack-baseline /tmp/interp-blowfish-build
```

The check covers existing HTML/XML/JSON endpoints, canonical URLs, redirects, heading/archive anchors, sitemap and RSS URLs, image front matter, fonts, comments, and search indexes. Use empty destination directories to avoid masking missing files with old output.
