## 1. Product summary
福岡市を中心とした観光名所を、写真と要点で分かりやすく探せるサイトを作る。  
旅行前の下調べにも、現地でスマホから使う場面にも適した、写真主導かつ情報整理された体験を目指す。

## 2. Design source and adaptation
この design.md は、Airbnb 系の DESIGN.md inspiration を参考にしつつ、本プロジェクト向けに再構成したものです。  
目指すのは次の3点です。

- 写真が主役
- あたたかいコーラル系アクセント
- 丸みのある親しみやすいUI

ただし、宿泊予約サイトの印象をそのまま再現するのではなく、観光情報サイトとして以下を強める。

- 一覧での比較しやすさ
- エリア・カテゴリの絞り込みやすさ
- 地図と住所の見つけやすさ
- 登録フォームの分かりやすさ

## 3. Impression keywords
- 写真主導
- あたたかい
- 親しみやすい
- 整理されている
- 旅行前にも現地利用にも強い

## 4. Target users
### Primary
- 福岡市で観光地を探したい国内旅行者
- スマホで現在地周辺や行き先候補を見たい人
- 写真を見て行き先を決めたい人

### Secondary
- 観光情報を登録・更新する運営者
- 将来的にスポット情報を追加する編集者

## 5. Core UX principles
1. 最初の画面で「何が見つかるサイトか」がすぐ分かること
2. 一覧は写真と最低限の要点だけで判断しやすいこと
3. 詳細ページでは住所・地図・画像・説明の位置が迷わないこと
4. スマホで片手操作しやすいこと
5. 登録フォームは長くても入力順が自然であること
6. UIの印象は明るいが、軽すぎないこと

## 6. Visual direction
### Overall tone
- 白を基調にした明るい画面
- 画像を大きく見せる
- コーラル系アクセントを主CTAに使う
- 余白を広めに取る
- カード・入力欄・ボタンは角を丸くする
- 影は控えめで、境界線や余白で整理する

### What to avoid
- 観光ポータルにありがちな情報過多
- 強すぎる装飾
- 色数の使いすぎ
- 過度に細い文字
- 無意味なアニメーション
- 画面ごとに異なるカード設計

## 7. Color system
### Brand colors
- Primary accent: `#FF385C`
- Primary accent hover / pressed: `#E00B41`
- Supporting deep accent: `#460479`

### Neutrals
- Text primary: `#222222`
- Text secondary: `#6A6A6A`
- Border: `#C1C1C1`
- Soft surface: `#F7F7F7`
- Page background: `#FFFFFF`

### Functional colors
- Link / map helper / info accent: `#428BFF`
- Error: `#C13515`
- Success: `#2E7D32`
- Warning: `#B26A00`

### Usage rules
- Primary accent は主CTAと重要なアクションに限定する
- Accent を画面全体に散らさない
- 本文や長文説明には中立色を使う
- エリアやカテゴリのバッジは彩度を抑える
- 地図周辺は色を増やしすぎず、情報の補助に徹する

## 8. Typography
### Font strategy
- Base: system sans-serif
- Japanese text should prioritize readability over novelty
- Display text should remain simple and not overly decorative

### Type scale
- Hero / page title: 32px / 700 / 1.25
- Section title: 24px / 700 / 1.35
- Card title: 20px / 600 / 1.3
- Body large: 16px / 400 / 1.7
- Body default: 14px / 400 / 1.7
- Meta / badge: 12px / 600 / 1.4
- Micro: 11px / 500 / 1.4

### Typography rules
- 日本語本文は行間を広めに取り、詰め込まない
- 長文説明は 14–16px を基本とする
- 一覧カードの説明は最大2行程度で省略する
- 住所やカテゴリは本文より一段小さくする
- 全画面で見出しの階層を統一する

## 9. Spacing system
Use an 8px base spacing system.

- 4px: icon / micro adjustment
- 8px: tight internal spacing
- 12px: badge and chip spacing
- 16px: standard card padding
- 24px: section gap
- 32px: large block spacing
- 48px: page section spacing
- 64px: hero spacing on desktop

### Rules
- カード内余白は最低 16px
- セクション間は最低 32px
- フォーム項目間は 16px を基準
- スマホでは狭くしすぎず、タップ余白を優先

## 10. Radius and elevation
### Radius
- Button: 10px
- Input: 12px
- Badge / chip: 999px
- Card: 20px
- Large media container: 24px
- Circular controls: 50%

### Shadow / elevation
- Default cards: very soft shadow only
- Hoverable cards on desktop: slight lift
- Mobile: avoid exaggerated shadows
- Focus states: visible, dark enough, keyboard friendly

## 11. Layout and container rules
### Container widths
- Mobile: full width with 16px side padding
- Tablet: 24px side padding
- Desktop main container: max-width 1200px
- Content-heavy detail text area: max-width around 720px for readability

### Grid rules
- Spot list:
  - mobile: 1 column
  - tablet: 2 columns
  - desktop: 3 columns
- Admin form:
  - mobile: 1 column
  - desktop: 2-column layout where appropriate
- Detail page:
  - mobile: stacked layout
  - desktop: image-first upper section, structured info below or alongside

## 12. Responsive behavior
### Mobile first
- Start all layout decisions from mobile
- Filters collapse into a compact control area
- Buttons should remain thumb-friendly
- Images should keep strong presence without pushing critical info too far below

### Tablet
- Increase column count for cards
- Keep filters easy to access
- Preserve readable line length

### Desktop
- Use wider media presentation
- Introduce more whitespace
- Show filters more persistently where useful
- Allow hover states, but never rely on hover alone

## 13. Header
### Structure
- Left: site logo / site name
- Center or below: optional search summary
- Right: navigation links
- On mobile, keep header compact

### Rules
- Header stays clean and light
- No overcrowded mega menu in MVP
- Main navigation should be immediately understandable:
  - Home
  - Spots
  - Register
  - Admin (if authenticated)

## 14. Footer
### Include
- site summary
- basic navigation
- copyright
- simple secondary links

### Rules
- Footer should not compete with main content
- Use subdued colors
- Keep spacing comfortable

## 15. Home page
### Goals
- Explain the site in one screen
- Lead users into list browsing quickly
- Highlight Fukuoka City as the main scope

### Recommended sections
1. Hero
2. Featured spots
3. Area shortcuts
4. Category shortcuts
5. Simple call to register a new spot

### Hero style
- Large photo-driven or image-backed block
- Clear title and subtext
- Primary CTA to browse spots
- Secondary CTA to register a spot

## 16. Spot list page
### Purpose
一覧ページは、ユーザーが短時間で候補を絞り込めることを最優先にする。

### Required elements
- page title
- filter area
- spot card grid
- empty state
- pagination or future-ready structure

### Spot card design
Each card should include:
- cover image
- spot name
- area badge
- category badge
- short description
- optional location hint

### Card rules
- Image ratio should be consistent
- Card title must be readable at a glance
- Description must be short
- Entire card can be clickable
- Hover effect only as subtle reinforcement
- Do not overload card with metadata

## 17. Spot detail page
### Information priority
1. Name
2. Images
3. Short summary
4. Address
5. Map
6. Long description
7. Category / area
8. Official link
9. Publish status for admin context

### Layout rules
- Above the fold should clearly identify the place
- Image section should feel premium but not oversized
- Address and map should be close to each other
- Official link should be easy to find
- Long text should be broken into readable paragraphs

### Media rules
- Main image should lead the page
- Secondary images can be gallery thumbnails or stacked cards
- Images should have rounded corners consistent with cards

## 18. Register / edit form
### Form principles
- Long forms must feel simple
- Group related fields
- Show clear labels
- Keep helper text short and useful
- Error messages must be specific

### Field grouping
#### Basic information
- name
- short description
- long description

#### Classification
- area
- category
- publish status

#### Location
- address
- latitude
- longitude
- map preview if feasible

#### Media
- image upload
- alt text
- cover image selection

#### External info
- official URL
- business hours

### Form UI rules
- Labels always visible
- Required fields clearly marked
- Submit button fixed in visual priority
- Avoid dense inline layouts on mobile
- Use vertical rhythm consistently

## 19. Buttons
### Variants
- Primary: solid coral accent
- Secondary: neutral outlined
- Tertiary: text or ghost style
- Destructive: reserved for delete actions

### Rules
- Primary action appears once per block when possible
- Button sizes should be tap-friendly
- Avoid multiple competing primary buttons in one section

## 20. Chips / badges
Use chips for:
- area
- category
- publish status

Rules:
- Small, rounded, low-noise
- Keep text short
- Do not use too many colors
- Status colors should be meaningful and restrained

## 21. Navigation and wayfinding
- Users should always know where they are
- Page titles must be obvious
- Breadcrumbs may be used on detail/admin pages
- Back links on mobile should be simple and clear
- Avoid deep navigation structures in MVP

## 22. Map component
### Role
Map is supportive, not dominant.

### Rules
- Show map near address
- Use moderate height
- Give it rounded corners
- Do not let map overpower the image gallery
- On mobile, keep map compact enough to preserve information flow

## 23. Image handling
- Photography is a primary content type
- Use consistent aspect ratios in lists
- Avoid cropped faces or awkward landmarks when possible
- Rounded media containers should match card radius language
- Use object-fit rules consistently
- Always support alt text entry in admin forms

## 24. Accessibility
- Maintain clear text contrast
- Focus rings must remain visible
- All actions must be keyboard reachable on desktop
- Form labels must be explicit
- Error states must not rely on color alone
- Links and buttons should be visually distinguishable
- Image alt text should be available in content management flow

## 25. Implementation guidance
### Bootstrap usage
- Use Bootstrap grid, spacing utilities, forms, navbar, buttons, cards
- Add a small custom stylesheet for brand tokens and component refinement
- Avoid large amounts of one-off inline styling

### Recommended custom CSS scope
- color tokens
- card radius and hover behavior
- hero treatment
- badge styles
- image ratio helpers
- detail gallery spacing

## 26. Page-specific notes
### Home
Warm, welcoming, visually open

### Spot list
Efficient, scannable, image-led

### Spot detail
Informative, calm, trustworthy

### Register / edit
Structured, guided, low-stress

### Admin list
Simple, readable, utilitarian with the same visual language

## 27. Prohibited patterns
- loud gradients unrelated to the brand direction
- tight, crowded cards
- small tap targets
- inconsistent border radius
- random accent colors per page
- long unbroken paragraphs
- overly dark surfaces in the main public browsing flow
- decorative UI that reduces clarity

## 28. Consistency rules
When uncertain, prefer:
1. clearer hierarchy over more decoration
2. fewer colors over more colors
3. more whitespace over tighter packing
4. simpler cards over feature-heavy cards
5. predictable forms over clever layouts

## 29. Definition of done for UI
UI work is not done unless:
- mobile layout is checked
- desktop layout is checked
- list, detail, and form screens feel visually consistent
- spacing and typography follow this file
- primary and secondary actions are clearly distinguished
- cards, forms, and media share the same radius language
