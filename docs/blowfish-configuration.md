# Blowfish 설정 참고 문서

이 저장소를 수정하기 전에 읽는 설정 안내다. 공식 설정 문서를 저장소의 실제 파일과 연결하며, 전체 옵션의 의미와 기본값은 아래 원문에서 확인한다.

## 원문과 버전

- 공식 문서: <https://blowfish.page/docs/configuration/> — 2026-12-27 확인.
- 설치 버전: Blowfish `v3.14.0`, Git 서브모듈 `themes/blowfish/`. 실제 버전은 `git -C themes/blowfish describe --tags --always`로 확인한다.
- 설치 버전의 전체 설정 문서: [로컬 원문](../themes/blowfish/exampleSite/content/docs/configuration/index.md). 네트워크 없이도 읽을 수 있다.
- 주석이 포함된 기본 설정: [hugo.toml](../themes/blowfish/config/_default/hugo.toml), [params.toml](../themes/blowfish/config/_default/params.toml), [markup.toml](../themes/blowfish/config/_default/markup.toml).

공식 웹 문서는 계속 갱신된다. 옵션을 추가하기 전에 설치된 테마의 기본 설정과 템플릿에서 지원 여부를 확인한다. 서브모듈이 비어 있으면 [README의 개발 환경 안내](../README.md)에 따라 초기화한다.

## 어느 파일을 수정할까

공식 예시는 TOML이지만 이 저장소는 YAML을 사용한다. 설정은 `config/_default/`에서 수정하며, 같은 설정을 담는 루트 `hugo.toml`이나 TOML 파일을 추가하지 않는다. 다른 테마용 설정과 `*.blowfish-bak` 파일은 현재 Blowfish 설정 파일이 아니다.

| 파일 | 담당 설정 | 공식 문서 |
| --- | --- | --- |
| [hugo.yaml](../config/_default/hugo.yaml) | 도메인, 테마, 기본 언어, 페이지 수, 출력, taxonomy, permalink, Google Analytics | [Site configuration](https://blowfish.page/docs/configuration/#site-configuration) |
| [params.yaml](../config/_default/params.yaml) | 색상, 검색, 헤더, 홈, 글, 목록, 배경, 댓글, 광고 | [Theme parameters](https://blowfish.page/docs/configuration/#theme-parameters) |
| [languages.yaml](../config/_default/languages.yaml) | `ko`·`en`의 언어 정보, 제목, 표시 순서, 날짜 형식 | [Language and i18n](https://blowfish.page/docs/configuration/#language-and-i18n) |
| [menu.yaml](../config/_default/menu.yaml) | 메뉴 항목, URL, 아이콘, 표시 순서 | [Menus](https://blowfish.page/docs/configuration/#menus) |
| [markup.yaml](../config/_default/markup.yaml) | Goldmark, HTML 렌더링, 목차 범위, 코드 하이라이트 | [Other configuration files](https://blowfish.page/docs/configuration/#other-configuration-files) |
| [related.yaml](../config/_default/related.yaml) | 관련 글의 기준, 임계값, 태그·카테고리 가중치 | [Article의 showRelatedContent](https://blowfish.page/docs/configuration/#article) |
| [module.yaml](../config/_default/module.yaml) | `assets`, `static`, 기존 업로드 경로의 Hugo mount | 설치 버전의 [module.toml](../themes/blowfish/config/_default/module.toml) |

공식 문서의 점 표기는 YAML의 중첩 구조를 뜻한다. 예를 들어 `article.showTableOfContents`는 `params.yaml`에 다음처럼 쓴다. 이 파일 전체가 테마 파라미터이므로 바깥에 `params:`를 붙이지 않는다.

```yaml
article:
    showTableOfContents: true
```

반면 `languages.yaml`의 언어별 파라미터는 기존 `ko.params` 또는 `en.params` 아래에 둔다. 기본 언어와 언어 설정 키를 일치시킨다.

## 현재 설정과 의존 관계

아래 값은 공식 기본값이 아니라 이 저장소의 현재 설정이다.

| 항목 | 현재 설정 |
| --- | --- |
| 사이트 | `baseurl: https://interp.blog/`, `theme: blowfish` |
| 언어 | `DefaultContentLanguage: ko`, `hasCJKLanguage: true`, 한국어·영어 설정 |
| 페이지와 URL | `pagination.pagerSize: 9`, `pagination.path: page`, `post`·`page` permalink는 `/:slug/` |
| 출력과 분류 | `outputs.home: [HTML, RSS, JSON]`, 태그·카테고리 taxonomy |
| 색상 | `colorScheme: github`, `defaultAppearance: dark`, `autoSwitchAppearance: true` |
| 헤더와 홈 | `header.layout: floating`, `header.mobileMenuStyle: dropdown`, `homepage.layout: page`, `mainSections: [post]` |
| 배경 | `defaultBackgroundImage: images/site-background.svg`, `backgroundCanvas: true` |
| 글 | `article.showHero: true`, `article.heroStyle: background`, 목차·읽기 진행률·관련 글·댓글 활성화 |
| 목록과 분류 항목 | `list.cardView: true`, `term.cardView: true`, `groupByYear: false` |

- 검색은 `params.yaml`의 `enableSearch: true`와 `hugo.yaml`의 `outputs.home`에 있는 `JSON`이 함께 필요하다. 기존 `HTML`, `RSS` 출력도 유지한다.
- 코드 복사 버튼은 `enableCodeCopy: true`와 `markup.yaml`의 `highlight.noClasses: false`가 함께 필요하다.
- Hero는 해당 범위의 `showHero: true`와 `heroStyle`을 함께 설정한다. 지원 스타일은 `basic`, `big`, `background`, `thumbAndBackground`다.
- `layoutBackgroundBlur`는 `background`·`thumbAndBackground`에 적용되며, `layoutBackgroundHeaderSpace`는 `background`에 적용된다.
- `article`, `list`, `taxonomy`, `term`은 각각 글, 섹션 목록, 분류 목록, 개별 분류 항목의 설정이다. 화면을 바꿀 때 해당 범위를 수정한다.
- 관련 글은 `article.showRelatedContent`, `article.relatedContentLimit`와 `related.yaml`을 함께 확인한다. 현재 표시 한도는 6개다.
- `article.showComments`는 댓글 partial의 표시 여부를 제어한다. 실제 댓글 연동은 기존 `comments.giscus` 설정과 `layouts/`의 구현을 함께 확인한다. `layouts/partials/comments.html`은 giscus 테마를 `html.dark` 클래스에 맞추고, 클래스가 바뀔 때(토글·OS 설정 변경) `MutationObserver`로 giscus iframe에 `setConfig` 메시지를 보내 실시간으로 동기화한다.
- `enableStructuredBreadcrumbs`는 콘텐츠 경로와 URL 구조가 일치하는지 확인하고 사용한다. 이 사이트는 `/:slug/` permalink를 쓰므로 URL 관련 변경 시 주의한다.

Footer, Sitemap, Firebase, 분석 서비스, 후원, 사이트 인증, RSSNext, 광고 등의 전체 옵션은 [Theme parameters](https://blowfish.page/docs/configuration/#theme-parameters)와 로컬 원문에 있다. 기존 Google Analytics는 `hugo.yaml`의 `services.googleAnalytics`, AdSense는 `params.yaml`의 `advertisement.adsense`에서 설정한다.

## 글별 설정과 저장소 커스텀 동작

글 하나에만 적용할 옵션은 해당 콘텐츠의 front matter에 둔다. 지원되는 재정의 항목은 [Front Matter 문서](https://blowfish.page/docs/front-matter/)에서 확인한다. 전역 설정은 `params.yaml`, 언어별 설정은 `languages.yaml`에 둔다.

이 저장소는 `layouts/`와 `assets/`에서 테마 동작을 확장한다. 커스텀 항목을 공식 옵션으로 간주하지 않고, 변경 전에 해당 구현과 [README](../README.md)를 확인한다.

- 기존 `image`는 Blowfish의 `featureimage`와 함께 지원한다. 페이지 번들, 정적 이미지, 기존 공용 업로드 경로를 처리한다.
- `image_y`는 기존 이미지의 세로 위치를 지정한다. 명시적인 `imagePositionFeature`는 썸네일에서, `imagePosition`은 배경에서 우선한다.
- 글의 배경 이미지에서 `image_mode: wide`가 기본이다. `image_mode: fit`의 기준은 본문과 목차를 포함한 전체 콘텐츠 영역이다. 가로·정사각형 이미지는 이 영역을 채우도록 잘리며 `image_y` 또는 `imagePosition`으로 잘리는 위치를 조정한다. 세로 이미지는 전체가 보이도록 비율을 유지해 축소하고 콘텐츠 영역의 오른쪽에 배치한다. 세로 이미지에는 잘리는 부분이 없어 위치 설정으로 이동하지 않는다. `assets/js/hero-image-fit.js`는 이미지 로드 후에도 방향을 확인하므로 원격 이미지와 SVG에도 적용된다.
- `fit` 이미지의 중앙은 선명하게 유지하고 왼쪽·오른쪽·하단에는 약한 흐린 이미지 레이어와 투명도 그라데이션을 겹쳐 테마의 물결 애니메이션 배경으로 자연스럽게 이어지게 한다. 하단 투명 효과는 이미지 높이의 60%부터 시작하며, 흐린 레이어는 10px 블러와 0.3 투명도를 사용한다. `layoutBackgroundBlur`가 켜져 있고 기본 `fade` 스타일을 쓰면 `assets/js/hero-scroll-fade.js`가 스크롤에 따라 이미지를 물결 배경으로 사라지게 한다. 전체 이미지의 스크롤 블러는 150px 이후에 시작해 최대 8px로 제한한다. 접근성 설정에서 블러를 비활성화한 경우 흐린 레이어와 스크롤 블러를 생략하며 투명도 효과는 유지한다. 배경 이미지를 숨기면 흐린 레이어도 함께 숨긴다. 목록의 썸네일에는 이 배경 배치를 적용하지 않는다.
- `post` 글은 목차가 렌더링되지 않으면(`showTableOfContents: false`이거나 제목이 없는 글) 본문·이전/다음 글·댓글 영역이 목차 칸(20rem)만큼 넓어진다. `layouts/partials/extend-head-uncached.html`이 `lg` 이상에서 `.article-content`와 `article > footer`의 `max-width`를 `calc(65ch + 20rem)`으로 덮어쓴다. 목차 표시 조건은 테마 `single.html`과 동일하게 계산한다.
- 기존 가운데 정렬 이미지, figure 캡션, emoji admonition, Paperozi 폰트의 동작은 README에 기록되어 있다.
- `layouts/partials/icon.html`은 테마의 icon partial을 덮어써 `{icon=":books:"}` 같은 이모지 이름도 `emojify`로 렌더링한다. SVG 아이콘 이름이 우선한다.
- `layouts/_default/single.html`은 테마 `single.html`을 복사해 글 헤더의 제목(`h1`) 바로 아래에 front matter `description`을 `<p>`로 표시하도록 한 줄 추가한 파일이다. 테마를 업데이트할 때 테마의 `single.html`과 다시 비교한다.
- `layouts/partials/article-link/card.html`·`card-related.html`(홈·목록·관련 글 카드)은 제목 아래에 front matter `description`을 최대 2줄로 표시한다. 한국어 날짜 형식은 `languages.yaml`의 `ko.params.dateFormat: 2006년 1월 2일`이며 영어는 `2006-01-02`를 유지한다.

## 변경 후 확인

문서 변경은 상대 링크와 `git diff --check`로 검증한다. 설정과 화면 변경은 CI 기준인 Hugo `0.173.0` Extended로 새 임시 디렉터리에 빌드하고, 변경한 페이지와 기능을 확인한다.

```sh
hugo --minify --destination "$(mktemp -d /tmp/interp-blowfish.XXXXXX)"
```

테마 교체 시 URL과 출력 호환성 검증은 [README](../README.md)의 `scripts/check-theme-migration.py` 절차를 따른다.
