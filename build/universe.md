# Candidate universe

Written by `tff-catalog universe` (milestone-1 step 4). Every universe key is in a family, kept out by the alias table, or unmapped.

| Measure | Count |
|---|---|
| Families | 3131 |
| Eligible families | 2776 |
| Dropped families | 355 |
| Keys in a family | 9117 |
| Keys kept out of every family | 98 |
| Unmapped keys (must be 0) | 0 |

## Per source

| Source | Families | Eligible | Dropped |
|---|---|---|---|
| fontist | 617 | 330 | 287 |
| fontsource | 2138 | 2093 | 45 |
| foundries | 102 | 102 | 0 |
| google_metadata | 1961 | 1934 | 27 |
| google_repo | 2025 | 1990 | 35 |
| homebrew_casks | 2484 | 2422 | 62 |
| nerdfonts | 65 | 64 | 1 |

## Keys per namespace

| Namespace | In a family | Kept out | Unmapped |
|---|---|---|---|
| brew-cask | 2596 | 22 | 0 |
| fontist-formula | 181 | 63 | 0 |
| foundry-family | 102 | 0 | 0 |
| fs-id | 2167 | 9 | 0 |
| gf-dir | 2042 | 0 | 0 |
| gf-family | 1961 | 0 | 0 |
| nerd-folder | 68 | 4 | 0 |

## Drop reasons

| Reason | Families |
|---|---|
| icon | 10 |
| emoji | 4 |
| symbol | 35 |
| barcode | 7 |
| math | 25 |
| music | 4 |
| proprietary | 270 |
| non-font | 0 |

## Dropped families

| Id | Family | Reason | Sources |
|---|---|---|---|
| abadi-mt-condensed-extra-bold | Abadi MT Condensed Extra Bold | proprietary | fontist |
| abadi-mt-condensed-light | Abadi MT Condensed Light | proprietary | fontist |
| academicons | Academicons | icon | homebrew_casks |
| adobe-arabic | Adobe Arabic | proprietary | fontist |
| adobe-devanagari | Adobe Devanagari | proprietary | fontist |
| adobe-fan-heiti-std | Adobe Fan Heiti Std | proprietary | fontist |
| adobe-gothic-std | Adobe Gothic Std | proprietary | fontist |
| adobe-hebrew | Adobe Hebrew | proprietary | fontist |
| adobe-heiti-std | Adobe Heiti Std | proprietary | fontist |
| adobe-ming-std | Adobe Ming Std | proprietary | fontist |
| adobe-myungjo-std | Adobe Myungjo Std | proprietary | fontist |
| adobe-pi-std | Adobe Pi Std | proprietary | fontist |
| adobe-song-std | Adobe Song Std | proprietary | fontist |
| adobe-thai | Adobe Thai | proprietary | fontist |
| aga-arabesque | AGA Arabesque | proprietary | fontist |
| aga-arabesque-desktop | AGA Arabesque Desktop | proprietary | fontist |
| akhbar-mt | Akhbar MT | proprietary | fontist |
| ami-r | Ami R | proprietary | fontist |
| arabic-typesetting | Arabic Typesetting | proprietary | fontist |
| arial-narrow | Arial Narrow | proprietary | fontist |
| arial-rounded-mt-bold | Arial Rounded MT Bold | proprietary | fontist |
| baskerville-old-face | Baskerville Old Face | proprietary | fontist |
| bauhaus-93 | Bauhaus 93 | proprietary | fontist |
| bell-mt | Bell MT | proprietary | fontist |
| bernard-mt-condensed | Bernard MT Condensed | proprietary | fontist |
| betania-patmos-guide-line | Betania Patmos Guide Line | symbol | fontsource, google_repo, homebrew_casks |
| bold-italic-art | Bold Italic Art | proprietary | fontist |
| bonum-math | Bonum Math | math | homebrew_casks |
| book-antiqua | Book Antiqua | proprietary | fontist |
| bookman-old-style | Bookman Old Style | proprietary | fontist |
| bookshelf-symbol-7 | Bookshelf Symbol 7 | symbol | fontist |
| braggadocio | Braggadocio | proprietary | fontist |
| bravura | Bravura | music | fontsource, homebrew_casks |
| bravura-text | Bravura Text | music | fontsource |
| britannic-bold | Britannic Bold | proprietary | fontist |
| calibri | Calibri | proprietary | fontist |
| calisto-mt | Calisto MT | proprietary | fontist |
| cambria | Cambria | proprietary | fontist |
| cambria-math | Cambria Math | math | fontist |
| candara | Candara | proprietary | fontist |
| century | Century | proprietary | fontist |
| century-gothic | Century Gothic | proprietary | fontist |
| century-schoolbook | Century Schoolbook | proprietary | fontist |
| codicon | Codicon | icon | homebrew_casks |
| colonna-mt | Colonna MT | proprietary | fontist |
| comic-sans-ms | Comic Sans MS | proprietary | fontist |
| consolas | Consolas | proprietary | fontist |
| constantia | Constantia | proprietary | fontist |
| copperplate-gothic-bold | Copperplate Gothic Bold | proprietary | fontist |
| corbel | Corbel | proprietary | fontist |
| courier-std | Courier Std | proprietary | fontist |
| curlz-mt | Curlz MT | proprietary | fontist |
| d050000l | D050000L | symbol | fontist |
| decotype-naskh | DecoType Naskh | proprietary | fontist |
| decotype-naskh-extensions | DecoType Naskh Extensions | proprietary | fontist |
| decotype-naskh-special | DecoType Naskh Special | proprietary | fontist |
| decotype-naskh-swashes | DecoType Naskh Swashes | proprietary | fontist |
| decotype-naskh-variants | DecoType Naskh Variants | proprietary | fontist |
| decotype-thuluth | DecoType Thuluth | proprietary | fontist |
| dejavu-math | DejaVu Math | math | fontsource |
| dejavu-math-tex-gyre | DejaVu Math TeX Gyre | math | fontist |
| dengxian | DengXian | proprietary | fontist |
| desdemona | Desdemona | proprietary | fontist |
| devicons | Devicons | icon | homebrew_casks |
| diwani-bent | Diwani Bent | proprietary | fontist |
| diwani-letter | Diwani Letter | proprietary | fontist |
| diwani-outline-shaded | Diwani Outline Shaded | proprietary | fontist |
| diwani-simple-outline | Diwani Simple Outline | proprietary | fontist |
| diwani-simple-outline-2 | Diwani Simple Outline 2 | proprietary | fontist |
| diwani-simple-striped | Diwani Simple Striped | proprietary | fontist |
| dseg-weather | DSEG Weather | icon | fontsource |
| edwardian-script-itc | Edwardian Script ITC | proprietary | fontist |
| engravers-mt | Engravers MT | proprietary | fontist |
| eurostile | Eurostile | proprietary | fontist |
| expo-m | Expo M | proprietary | fontist |
| fangsong | FangSong | proprietary | fontist |
| farsi-simple-bold | Farsi Simple Bold | proprietary | fontist |
| farsi-simple-outline | Farsi Simple Outline | proprietary | fontist |
| flow-block | Flow Block | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| flow-circular | Flow Circular | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| flow-rounded | Flow Rounded | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| footlight-mt-light | Footlight MT Light | proprietary | fontist |
| foundation-icons | Foundation Icons | icon | homebrew_casks |
| franklin-gothic-book | Franklin Gothic Book | proprietary | fontist |
| franklin-gothic-demi | Franklin Gothic Demi | proprietary | fontist |
| franklin-gothic-demi-cond | Franklin Gothic Demi Cond | proprietary | fontist |
| franklin-gothic-heavy | Franklin Gothic Heavy | proprietary | fontist |
| franklin-gothic-medium | Franklin Gothic Medium | proprietary | fontist |
| franklin-gothic-medium-cond | Franklin Gothic Medium Cond | proprietary | fontist |
| fzshuti | FZShuTi | proprietary | fontist |
| fzyaoti | FZYaoTi | proprietary | fontist |
| gabriola | Gabriola | proprietary | fontist |
| garamond | Garamond | proprietary | fontist |
| gill-sans-mt | Gill Sans MT | proprietary | fontist |
| gill-sans-mt-condensed | Gill Sans MT Condensed | proprietary | fontist |
| gill-sans-mt-ext-condensed-bold | Gill Sans MT Ext Condensed Bold | proprietary | fontist |
| gill-sans-ultra-bold | Gill Sans Ultra Bold | proprietary | fontist |
| gloucester-mt-extra-condensed | Gloucester MT Extra Condensed | proprietary | fontist |
| goudy-old-style | Goudy Old Style | proprietary | fontist |
| guttman-aharoni | Guttman Aharoni | proprietary | fontist |
| guttman-aram | Guttman-Aram | proprietary | fontist |
| guttman-courmir | Guttman-CourMir | proprietary | fontist |
| guttman-drogolin | Guttman Drogolin | proprietary | fontist |
| guttman-frank | Guttman Frank | proprietary | fontist |
| guttman-frnew | Guttman Frnew | proprietary | fontist |
| guttman-haim | Guttman Haim | proprietary | fontist |
| guttman-haim-condensed | Guttman Haim-Condensed | proprietary | fontist |
| guttman-hatzvi | Guttman Hatzvi | proprietary | fontist |
| guttman-kav | Guttman Kav | proprietary | fontist |
| guttman-kav-light | Guttman Kav-Light | proprietary | fontist |
| guttman-logo1 | Guttman Logo1 | proprietary | fontist |
| guttman-mantova | Guttman Mantova | proprietary | fontist |
| guttman-mantova-decor | Guttman Mantova-Decor | proprietary | fontist |
| guttman-miryam | Guttman Miryam | proprietary | fontist |
| guttman-myamfix | Guttman Myamfix | proprietary | fontist |
| guttman-rashi | Guttman Rashi | proprietary | fontist |
| guttman-stam | Guttman Stam | proprietary | fontist |
| guttman-stam1 | Guttman Stam1 | proprietary | fontist |
| guttman-vilna | Guttman Vilna | proprietary | fontist |
| guttman-yad | Guttman Yad | proprietary | fontist |
| guttman-yad-brush | Guttman Yad-Brush | proprietary | fontist |
| guttman-yad-light | Guttman Yad-Light | proprietary | fontist |
| haettenschweiler | Haettenschweiler | proprietary | fontist |
| harrington | Harrington | proprietary | fontist |
| headline-r | Headline R | proprietary | fontist |
| hggothice | HGGothicE | proprietary | fontist |
| hggothicm | HGGothicM | proprietary | fontist |
| hggyoshotai | HGGyoshotai | proprietary | fontist |
| hgkyokashotai | HGKyokashotai | proprietary | fontist |
| hgmarugothicmpro | HGMaruGothicMPRO | proprietary | fontist |
| hgminchob | HGMinchoB | proprietary | fontist |
| hgminchoe | HGMinchoE | proprietary | fontist |
| hgpgothice | HGPGothicE | proprietary | fontist |
| hgpgothicm | HGPGothicM | proprietary | fontist |
| hgpgyoshotai | HGPGyoshotai | proprietary | fontist |
| hgpkyokashotai | HGPKyokashotai | proprietary | fontist |
| hgpminchob | HGPMinchoB | proprietary | fontist |
| hgpminchoe | HGPMinchoE | proprietary | fontist |
| hgpsoeikakugothicub | HGPSoeiKakugothicUB | proprietary | fontist |
| hgpsoeikakupoptai | HGPSoeiKakupoptai | proprietary | fontist |
| hgpsoeipresenceeb | HGPSoeiPresenceEB | proprietary | fontist |
| hgseikaishotaipro | HGSeikaishotaiPRO | proprietary | fontist |
| hgsgothice | HGSGothicE | proprietary | fontist |
| hgsgothicm | HGSGothicM | proprietary | fontist |
| hgsgyoshotai | HGSGyoshotai | proprietary | fontist |
| hgskyokashotai | HGSKyokashotai | proprietary | fontist |
| hgsminchob | HGSMinchoB | proprietary | fontist |
| hgsminchoe | HGSMinchoE | proprietary | fontist |
| hgsoeikakugothicub | HGSoeiKakugothicUB | proprietary | fontist |
| hgsoeikakupoptai | HGSoeiKakupoptai | proprietary | fontist |
| hgsoeipresenceeb | HGSoeiPresenceEB | proprietary | fontist |
| hgssoeikakugothicub | HGSSoeiKakugothicUB | proprietary | fontist |
| hgssoeikakupoptai | HGSSoeiKakupoptai | proprietary | fontist |
| hgssoeipresenceeb | HGSSoeiPresenceEB | proprietary | fontist |
| hygothic-extra | HYGothic-Extra | proprietary | fontist |
| hygothic-medium | HYGothic-Medium | proprietary | fontist |
| hygraphic-medium | HYGraphic-Medium | proprietary | fontist |
| hygungso-bold | HYGungSo-Bold | proprietary | fontist |
| hyheadline-medium | HYHeadLine-Medium | proprietary | fontist |
| hymyeongjo-extra | HYMyeongJo-Extra | proprietary | fontist |
| hypmokgak-bold | HYPMokGak-Bold | proprietary | fontist |
| hypost-light | HYPost-Light | proprietary | fontist |
| hypost-medium | HYPost-Medium | proprietary | fontist |
| hyshortsamul-medium | HYShortSamul-Medium | proprietary | fontist |
| hysinmyeongjo-medium | HYSinMyeongJo-Medium | proprietary | fontist |
| ibm-plex-math | IBM Plex Math | math | homebrew_casks |
| imprint-mt-shadow | Imprint MT Shadow | proprietary | fontist |
| italic-outline-art | Italic Outline Art | proprietary | fontist |
| jsmath-cmbx10 | jsMath cmbx10 | math | fontsource, google_repo, homebrew_casks |
| jsmath-cmex10 | jsMath cmex10 | math | fontsource, google_repo, homebrew_casks |
| jsmath-cmmi10 | jsMath cmmi10 | math | fontsource, google_repo, homebrew_casks |
| jsmath-cmr10 | jsMath cmr10 | math | fontsource, google_repo, homebrew_casks |
| jsmath-cmsy10 | jsMath cmsy10 | math | fontsource, google_repo, homebrew_casks |
| jsmath-cmti10 | jsMath cmti10 | math | fontsource, google_repo, homebrew_casks |
| kaiti | KaiTi | proprietary | fontist |
| kino-mt | Kino MT | proprietary | fontist |
| kozuka-gothic-pr6n | Kozuka Gothic Pr6N | proprietary | fontist |
| kozuka-mincho-pr6n | Kozuka Mincho Pr6N | proprietary | fontist |
| kufi-extended-outline | Kufi Extended Outline | proprietary | fontist |
| kufi-outline-shaded | Kufi Outline Shaded | proprietary | fontist |
| latin-modern-math | Latin Modern Math | math | homebrew_casks |
| led-italic-font | Led Italic Font | proprietary | fontist |
| libertinus-math | Libertinus Math | math | fontist, fontsource, google_metadata, google_repo, homebrew_casks |
| libre-barcode-128 | Libre Barcode 128 | barcode | fontsource, google_metadata, google_repo, homebrew_casks |
| libre-barcode-128-text | Libre Barcode 128 Text | barcode | fontsource, google_metadata, google_repo, homebrew_casks |
| libre-barcode-39 | Libre Barcode 39 | barcode | fontsource, google_metadata, google_repo, homebrew_casks |
| libre-barcode-39-extended | Libre Barcode 39 Extended | barcode | fontsource, google_metadata, google_repo, homebrew_casks |
| libre-barcode-39-extended-text | Libre Barcode 39 Extended Text | barcode | fontsource, google_metadata, google_repo, homebrew_casks |
| libre-barcode-39-text | Libre Barcode 39 Text | barcode | fontsource, google_metadata, google_repo, homebrew_casks |
| libre-barcode-ean13-text | Libre Barcode EAN13 Text | barcode | fontsource, google_metadata, google_repo, homebrew_casks |
| ligature-symbols | Ligature Symbols | symbol | homebrew_casks |
| linefont | Linefont | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| lisu | LiSu | proprietary | fontist |
| lucida-blackletter | Lucida Blackletter | proprietary | fontist |
| lucida-bright | Lucida Bright | proprietary | fontist |
| lucida-calligraphy | Lucida Calligraphy | proprietary | fontist |
| lucida-console | Lucida Console | proprietary | fontist |
| lucida-fax | Lucida Fax | proprietary | fontist |
| lucida-grande | Lucida Grande | proprietary | fontist |
| lucida-handwriting | Lucida Handwriting | proprietary | fontist |
| lucida-sans | Lucida Sans | proprietary | fontist |
| lucida-sans-typewriter | Lucida Sans Typewriter | proprietary | fontist |
| lucida-sans-unicode | Lucida Sans Unicode | proprietary | fontist |
| magic-r | Magic R | proprietary | fontist |
| malgun-gothic | Malgun Gothic | proprietary | fontist |
| marlett | Marlett | symbol | fontist |
| material-design-icons-webfont | Material Design Icons Webfont | icon | homebrew_casks |
| matura-mt-script-capitals | Matura MT Script Capitals | proprietary | fontist |
| meiryo | Meiryo | proprietary | fontist |
| microsoft-himalaya | Microsoft Himalaya | proprietary | fontist |
| microsoft-jhenghei | Microsoft JhengHei | proprietary | fontist |
| microsoft-new-tai-lue | Microsoft New Tai Lue | proprietary | fontist |
| microsoft-sans-serif | Microsoft Sans Serif | proprietary | fontist |
| microsoft-tai-le | Microsoft Tai Le | proprietary | fontist |
| microsoft-yahei | Microsoft YaHei | proprietary | fontist |
| microsoft-yi-baiti | Microsoft Yi Baiti | proprietary | fontist |
| ming-for-iso10646 | Ming(for ISO10646) | proprietary | fontist |
| mingliu | MingLiU | proprietary | fontist |
| mingliu-extb | MingLiU-ExtB | proprietary | fontist |
| mingliu-hkscs | MingLiU_HKSCS | proprietary | fontist |
| mingliu-hkscs-extb | MingLiU_HKSCS-ExtB | proprietary | fontist |
| mistral | Mistral | proprietary | fontist |
| mitimasu | Mitimasu | proprietary | fontist |
| modern-no-20 | Modern No. 20 | proprietary | fontist |
| moeumt-r | MoeumT R | proprietary | fontist |
| mongolian-baiti | Mongolian Baiti | proprietary | fontist |
| monotype-corsiva | Monotype Corsiva | proprietary | fontist |
| monotype-hadassah | Monotype Hadassah | proprietary | fontist |
| monotype-koufi | Monotype Koufi | proprietary | fontist |
| monotype-sorts | Monotype Sorts | proprietary | fontist |
| ms-gothic | MS Gothic | proprietary | fontist |
| ms-mincho | MS Mincho | proprietary | fontist |
| ms-pgothic | MS PGothic | proprietary | fontist |
| ms-pmincho | MS PMincho | proprietary | fontist |
| ms-reference-sans-serif | MS Reference Sans Serif | proprietary | fontist |
| ms-reference-specialty | MS Reference Specialty | proprietary | fontist |
| ms-ui-gothic | MS UI Gothic | proprietary | fontist |
| mt-extra | MT Extra | proprietary | fontist |
| mudir-mt | Mudir MT | proprietary | fontist |
| mynaui-icons | MynaUI Icons | icon | homebrew_casks |
| myriad-arabic | Myriad Arabic | proprietary | fontist |
| myriad-cad | Myriad CAD | proprietary | fontist |
| myriad-hebrew | Myriad Hebrew | proprietary | fontist |
| new-gulim | New Gulim | proprietary | fontist |
| new-york | New York | proprietary | homebrew_casks |
| newcomputermodernmath | NewComputerModernMath | math | fontist |
| newcomputermodernsansmath | NewComputerModernSansMath | math | fontist |
| news-gothic-mt | News Gothic MT | proprietary | fontist |
| noto-color-emoji | Noto Color Emoji | emoji | fontsource, google_metadata, google_repo, homebrew_casks |
| noto-color-emoji-compat-test | Noto Color Emoji Compat Test | emoji | fontsource, google_repo, homebrew_casks |
| noto-emoji | Noto Emoji | emoji | fontsource, google_metadata, google_repo, homebrew_casks |
| noto-music | Noto Music | music | fontsource, google_metadata, google_repo, homebrew_casks |
| noto-sans-math | Noto Sans Math | math | fontsource, google_metadata, google_repo, homebrew_casks |
| noto-sans-symbols | Noto Sans Symbols | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| noto-sans-symbols-2 | Noto Sans Symbols 2 | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| noto-znamenny-musical-notation | Noto Znamenny Musical Notation | music | fontsource, google_metadata, google_repo, homebrew_casks |
| ocrb | OCRB | proprietary | fontist |
| old-antic-bold | Old Antic Bold | proprietary | fontist |
| old-antic-decorative | Old Antic Decorative | proprietary | fontist |
| old-antic-outline | Old Antic Outline | proprietary | fontist |
| old-antic-outline-shaded | Old Antic Outline Shaded | proprietary | fontist |
| onyx | Onyx | proprietary | fontist |
| open-iconic | Open Iconic | icon | homebrew_casks |
| pagella-math | Pagella Math | math | homebrew_casks |
| palatino-linotype | Palatino Linotype | proprietary | fontist |
| perpetua | Perpetua | proprietary | fontist |
| perpetua-titling-mt | Perpetua Titling MT | proprietary | fontist |
| pmingliu | PMingLiU | proprietary | fontist |
| pmingliu-extb | PMingLiU-ExtB | proprietary | fontist |
| pt-bold-arch | PT Bold Arch | proprietary | fontist |
| pt-bold-broken | PT Bold Broken | proprietary | fontist |
| pt-bold-dusky | PT Bold Dusky | proprietary | fontist |
| pt-bold-heading | PT Bold Heading | proprietary | fontist |
| pt-bold-mirror | PT Bold Mirror | proprietary | fontist |
| pt-bold-stars | PT Bold Stars | proprietary | fontist |
| pt-separated-baloon | PT Separated Baloon | proprietary | fontist |
| pt-simple-bold-ruled | PT Simple Bold Ruled | proprietary | fontist |
| pyunji-r | Pyunji R | proprietary | fontist |
| redacted | Redacted | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| redacted-script | Redacted Script | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| rockwell | Rockwell | proprietary | fontist |
| rockwell-condensed | Rockwell Condensed | proprietary | fontist |
| rockwell-extra-bold | Rockwell Extra Bold | proprietary | fontist |
| san-francisco-arabic | San Francisco Arabic | proprietary | homebrew_casks |
| san-francisco-armenian | San Francisco Armenian | proprietary | homebrew_casks |
| san-francisco-compact | San Francisco Compact | proprietary | homebrew_casks |
| san-francisco-georgian | San Francisco Georgian | proprietary | homebrew_casks |
| san-francisco-hebrew | San Francisco Hebrew | proprietary | homebrew_casks |
| san-francisco-mono | San Francisco Mono | proprietary | homebrew_casks |
| san-francisco-pro | San Francisco Pro | proprietary | homebrew_casks |
| schola-math | Schola Math | math | homebrew_casks |
| segoe-print | Segoe Print | proprietary | fontist |
| segoe-script | Segoe Script | proprietary | fontist |
| segoe-ui | Segoe UI | proprietary | fontist |
| simhei | SimHei | proprietary | fontist |
| simple-bold-jut-out | Simple Bold Jut Out | proprietary | fontist |
| simple-icons | Simple Icons | icon | homebrew_casks |
| simple-indust-outline | Simple Indust Outline | proprietary | fontist |
| simple-indust-shaded | Simple Indust Shaded | proprietary | fontist |
| simple-outline-pat | Simple Outline Pat | proprietary | fontist |
| simsun | SimSun | proprietary | fontist |
| simsun-18030 | SimSun-18030 | proprietary | fontist |
| simsun-extb | SimSun-ExtB | proprietary | fontist |
| standard-symbols-ps | Standard Symbols PS | symbol | fontist |
| stcaiyun | STCaiyun | proprietary | fontist |
| stencil | Stencil | proprietary | fontist |
| stfangsong | STFangsong | proprietary | fontist |
| sthupo | STHupo | proprietary | fontist |
| stix-two-math | STIX Two Math | math | fontist, fontsource, google_metadata, google_repo, homebrew_casks |
| stkaiti | STKaiti | proprietary | fontist |
| stliti | STLiti | proprietary | fontist |
| stsong | STSong | proprietary | fontist |
| stxihei | STXihei | proprietary | fontist |
| stxingkai | STXingkai | proprietary | fontist |
| stxinwei | STXinwei | proprietary | fontist |
| stzhongsong | STZhongsong | proprietary | fontist |
| symbol | Symbol | symbol | fontist |
| symbols-only | Symbols Only | icon | homebrew_casks, nerdfonts |
| tahoma | Tahoma | proprietary | fontist |
| termes-math | Termes Math | math | homebrew_casks |
| tex-gyre-bonum-math | TeX Gyre Bonum Math | math | fontist |
| tex-gyre-dejavu-math | TeX Gyre DejaVu Math | math | fontist |
| tex-gyre-pagella-math | TeX Gyre Pagella Math | math | fontist |
| tex-gyre-schola-math | TeX Gyre Schola Math | math | fontist |
| tex-gyre-termes-math | TeX Gyre Termes Math | math | fontist |
| tw-cen-mt | Tw Cen MT | proprietary | fontist |
| tw-cen-mt-condensed | Tw Cen MT Condensed | proprietary | fontist |
| tw-cen-mt-condensed-extra-bold | Tw Cen MT Condensed Extra Bold | proprietary | fontist |
| twitter-color-emoji | Twitter Color Emoji | emoji | homebrew_casks |
| wavefont | Wavefont | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| webdings | Webdings | symbol | fontist, homebrew_casks |
| wide-latin | Wide Latin | proprietary | fontist |
| wine-marlett | Wine Marlett | symbol | fontist |
| wine-symbol | Wine Symbol | symbol | fontist |
| wine-webdings | Wine Webdings | symbol | fontist |
| wine-wingdings | Wine Wingdings | symbol | fontist |
| wingdings | Wingdings | symbol | fontist |
| wingdings-2 | Wingdings 2 | symbol | fontist |
| wingdings-3 | Wingdings 3 | symbol | fontist |
| wx-symbols | wx_symbols | symbol | fontist |
| yakuhanjp | YakuHanJP | symbol | fontsource |
| yakuhanjps | YakuHanJPs | symbol | fontsource |
| yakuhanmp | YakuHanMP | symbol | fontsource |
| yakuhanmps | YakuHanMPs | symbol | fontsource |
| yakuhanrp | YakuHanRP | symbol | fontsource |
| yakuhanrps | YakuHanRPs | symbol | fontsource |
| yarndings-12 | Yarndings 12 | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| yarndings-12-charted | Yarndings 12 Charted | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| yarndings-20 | Yarndings 20 | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| yarndings-20-charted | Yarndings 20 Charted | symbol | fontsource, google_metadata, google_repo, homebrew_casks |
| yet-r | Yet R | proprietary | fontist |
| youyuan | YouYuan | proprietary | fontist |
| yu-gothic | Yu Gothic | proprietary | fontist |
| yu-gothic-ui | Yu Gothic UI | proprietary | fontist |
| yu-mincho | Yu Mincho | proprietary | fontist |

## Unmapped keys

None.

## Keys kept out of every family

| Namespace | Key | Why |
|---|---|---|
| brew-cask | font-adwaita | bundle |
| brew-cask | font-bitstream-vera | bundle |
| brew-cask | font-dejavu | bundle |
| brew-cask | font-fontawesome | ineligible:icon |
| brew-cask | font-icomoon | ineligible:icon |
| brew-cask | font-im-writing-nerd-font | bundle |
| brew-cask | font-liberation | bundle |
| brew-cask | font-libertinus | bundle |
| brew-cask | font-m+-nerd-font | bundle |
| brew-cask | font-material-icons | ineligible:icon |
| brew-cask | font-material-symbols | ineligible:icon |
| brew-cask | font-monaspace | bundle |
| brew-cask | font-monaspace-frozen | bundle |
| brew-cask | font-monaspace-nf | bundle |
| brew-cask | font-monaspace-var | bundle |
| brew-cask | font-monaspice-nerd-font | bundle |
| brew-cask | font-noto-nerd-font | bundle |
| brew-cask | font-powerline-symbols | ineligible:icon |
| brew-cask | font-satoshi | ineligible:itf |
| brew-cask | font-simple-line-icons | ineligible:icon |
| brew-cask | font-stix | bundle |
| brew-cask | font-urw-base35 | bundle |
| fontist-formula | adobe_reader_19 | several-families |
| fontist-formula | adobe_reader_20 | ineligible:proprietary |
| fontist-formula | aptos | several-families |
| fontist-formula | arabic | several-families |
| fontist-formula | au | several-families |
| fontist-formula | au_passata_oblique | several-families |
| fontist-formula | buddhism | several-families |
| fontist-formula | chinese_simplified | several-families |
| fontist-formula | chinese_traditional | several-families |
| fontist-formula | cinderella | several-families |
| fontist-formula | cleartype | several-families |
| fontist-formula | dejavu | several-families |
| fontist-formula | dmca_sans_serif | several-families |
| fontist-formula | eb_garamond | several-families |
| fontist-formula | eurofix | several-families |
| fontist-formula | guttman | several-families |
| fontist-formula | ipa | several-families |
| fontist-formula | ipaex | several-families |
| fontist-formula | japanese | several-families |
| fontist-formula | joongnajoche | several-families |
| fontist-formula | kissinger_2 | several-families |
| fontist-formula | kodomorounded | several-families |
| fontist-formula | komorebi_gothic | several-families |
| fontist-formula | korean | several-families |
| fontist-formula | liberation | several-families |
| fontist-formula | libertinus | several-families |
| fontist-formula | lxgw_wenkai | several-families |
| fontist-formula | lxgw_wenkai_tc | several-families |
| fontist-formula | manabiya | several-families |
| fontist-formula | memoir | several-families |
| fontist-formula | mingliu | several-families |
| fontist-formula | montserrat | several-families |
| fontist-formula | ms_truetype | several-families |
| fontist-formula | new_computer_modern | several-families |
| fontist-formula | noto_sans_cjk | several-families |
| fontist-formula | noto_serif_cjk | several-families |
| fontist-formula | office_preview | several-families |
| fontist-formula | opensuse_webcore_fonts | several-families |
| fontist-formula | overpass | several-families |
| fontist-formula | pclinuxos_webcore_fonts | several-families |
| fontist-formula | shippori_antique | several-families |
| fontist-formula | shippori_mincho | several-families |
| fontist-formula | sil/alkalami | several-families |
| fontist-formula | sil/andika_apac_5.000 | several-families |
| fontist-formula | sil/dai_banna_sil | several-families |
| fontist-formula | sil/ezra_sil | several-families |
| fontist-formula | sil/ezra_sil_2.51 | several-families |
| fontist-formula | sil/khmer | several-families |
| fontist-formula | sil/khmer_7.100 | several-families |
| fontist-formula | sil/padauk | several-families |
| fontist-formula | sil/salaowu_1.000 | several-families |
| fontist-formula | sil/shimenkan | several-families |
| fontist-formula | sil/shimenkan_1.000 | several-families |
| fontist-formula | sil/shishan_hmd | several-families |
| fontist-formula | sil/shishan_hmd_1.100 | several-families |
| fontist-formula | source | several-families |
| fontist-formula | stix | several-families |
| fontist-formula | tex | several-families |
| fontist-formula | tex_gyre_math | several-families |
| fontist-formula | urw-base35-fonts | several-families |
| fontist-formula | wd-xl_lubrifont | several-families |
| fontist-formula | wine | several-families |
| fontist-formula | yu | several-families |
| fs-id | material-icons | ineligible:icon |
| fs-id | material-icons-outlined | ineligible:icon |
| fs-id | material-icons-round | ineligible:icon |
| fs-id | material-icons-sharp | ineligible:icon |
| fs-id | material-icons-two-tone | ineligible:icon |
| fs-id | material-symbols | ineligible:icon |
| fs-id | material-symbols-outlined | ineligible:icon |
| fs-id | material-symbols-rounded | ineligible:icon |
| fs-id | material-symbols-sharp | ineligible:icon |
| nerd-folder | MPlus | bundle |
| nerd-folder | Monaspace | bundle |
| nerd-folder | Noto | bundle |
| nerd-folder | iA-Writer | bundle |

## New ids this run

| Id | Family | Minted from |
|---|---|---|
| agrave-pro | Agrave Pro | Agrave Pro |
| dinish | DINish | DINish |
| edwin | Edwin | Edwin |
| geist-serif | Geist Serif | Geist Serif |
| libron | Libron | Libron |
| madhuban | Madhuban | Madhuban |
| mengshen-pinyin-handwritten | Mengshen Pinyin Handwritten | Mengshen Pinyin Handwritten |
| nordwand-mono | Nordwand Mono | Nordwand Mono |
| palemonasmufi-bold | PalemonasMUFI Bold | PalemonasMUFI Bold |
| source-han-sans-hc-extralight | Source Han Sans HC ExtraLight | Source Han Sans HC ExtraLight |

## Display names changed this run (record the old name in data/aliases.csv)

None.

## Registry ids no source listed this run

| Id | Registry name |
|---|---|
| big-shoulders-display | Big Shoulders Display |
| big-shoulders-inline-display | Big Shoulders Inline Display |
| big-shoulders-inline-text | Big Shoulders Inline Text |
| big-shoulders-stencil-display | Big Shoulders Stencil Display |
| big-shoulders-stencil-text | Big Shoulders Stencil Text |
| big-shoulders-text | Big Shoulders Text |
| brill | Brill |
| charis | Charis |
| finlandica | Finlandica |
| gentium | Gentium |
| gentium-book | Gentium Book |
| nosifer-caps | Nosifer Caps |
| ofl-sorts-mill-goudy-tt | OFL Sorts Mill Goudy TT |
| rubik-one | Rubik One |
| sansita-one | Sansita One |
| scheherazade | Scheherazade |
| selawik | Selawik |
| sn-pro-font-family | SN Pro Font Family |
| text-font-for-musical-scores | Text font for musical scores |
| yaldevi-colombo | Yaldevi Colombo |

Every key's family is listed in build/review/universe-keys.md (not committed).
